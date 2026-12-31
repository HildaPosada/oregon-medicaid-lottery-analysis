"""Local-only analysis; outputs aggregate statistics, never participant rows."""
import argparse, json, sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import norm
from linearmodels.iv import IV2SLS

COLUMNS = {
 'oregonhie_ed_vars': ['person_id','sample_ed','any_visit_pre_ed','any_visit_ed','num_visit_pre_cens_ed','num_visit_cens_ed'],
 'oregonhie_descriptive_vars': ['person_id','household_id','treatment','numhh_list','birthyear_list','female_list','english_list','self_list','first_day_list','have_phone_list','pobox_list'],
 'oregonhie_stateprograms_vars': ['person_id','ohp_all_ever_firstn_30sep2009']}

def model_summary(fit, term):
    if hasattr(fit, 'std_errors'):
        ci=fit.conf_int().loc[term]; se=fit.std_errors[term]
    else:
        ci=fit.conf_int().loc[term]; se=fit.bse[term]
    return {'effect':float(fit.params[term]), 'se':float(se), 'ci_low':float(ci.iloc[0]), 'ci_high':float(ci.iloc[1]), 'p':float(fit.pvalues[term]), 'n':int(fit.nobs)}

def run(data_dir):
    tables={k:pd.read_stata(data_dir/(k+'.dta'), columns=v, convert_categoricals=False) for k,v in COLUMNS.items()}
    d=tables['oregonhie_ed_vars'].merge(tables['oregonhie_descriptive_vars'],on='person_id',how='left',validate='one_to_one',indicator=True)
    assert (d['_merge']=='both').all(); d=d.drop(columns='_merge')
    d=d.merge(tables['oregonhie_stateprograms_vars'],on='person_id',how='left',validate='one_to_one',indicator=True)
    assert (d['_merge']=='both').all(); d=d.drop(columns='_merge')
    assert len(d)==24646 and (d.sample_ed==1).all() and not d.person_id.duplicated().any()
    assert d.groupby('household_id').treatment.nunique().max()==1
    assert d.treatment.isin([0,1]).all()
    missing={k:int(v) for k,v in d.isna().sum().items() if v}
    coverage='ohp_all_ever_firstn_30sep2009'
    output={'study_sample':len(d),'groups':{str(int(k)):int(v) for k,v in d.treatment.value_counts().items()},'households':int(d.household_id.nunique()),'missing':missing,'outcomes':{},'balance':{}}
    conn=sqlite3.connect(':memory:')
    d[['treatment','any_visit_ed','num_visit_cens_ed']].to_sql('ed',conn,index=False)
    rows=conn.execute('SELECT treatment, COUNT(*), AVG(any_visit_ed), AVG(num_visit_cens_ed), COUNT(num_visit_cens_ed) FROM ed GROUP BY treatment ORDER BY treatment').fetchall()
    output['sql_descriptives']=[{'assignment':int(a),'n':n,'any_ed_mean':b,'censored_visit_mean':c,'censored_visit_n':e} for a,n,b,c,e in rows]
    conn.close()
    # Independent SQL and pandas group summaries must agree before results are reported.
    for row in output['sql_descriptives']:
        group=d.loc[d.treatment == row['assignment']]
        assert len(group) == row['n']
        assert np.isclose(group.any_visit_ed.mean(), row['any_ed_mean'])
        assert np.isclose(group.num_visit_cens_ed.mean(), row['censored_visit_mean'])
        assert group.num_visit_cens_ed.count() == row['censored_visit_n']
    for field in ['birthyear_list','female_list','english_list','self_list','first_day_list','have_phone_list','pobox_list','any_visit_pre_ed']:
        sub=d.dropna(subset=[field,'treatment','numhh_list','household_id'])
        fit=smf.ols(f'{field} ~ treatment + C(numhh_list)',data=sub).fit(cov_type='cluster',cov_kwds={'groups':sub.household_id})
        output['balance'][field]={'control_mean':float(sub.loc[sub.treatment==0,field].mean()),'treated_mean':float(sub.loc[sub.treatment==1,field].mean()),**model_summary(fit,'treatment')}
    for outcome,pre in [('any_visit_ed','any_visit_pre_ed'),('num_visit_cens_ed','num_visit_pre_cens_ed')]:
        sub=d.dropna(subset=[outcome,pre,coverage,'treatment','numhh_list','household_id']).copy()
        fit=smf.ols(f'{outcome} ~ treatment + C(numhh_list) + {pre}',data=sub).fit(cov_type='cluster',cov_kwds={'groups':sub.household_id})
        stage=smf.ols(f'{coverage} ~ treatment + C(numhh_list) + {pre}',data=sub).fit(cov_type='cluster',cov_kwds={'groups':sub.household_id})
        iv=IV2SLS.from_formula(f'{outcome} ~ 1 + C(numhh_list) + {pre} + [{coverage} ~ treatment]',data=sub).fit(cov_type='clustered',clusters=sub.household_id,debiased=True)
        output['outcomes'][outcome]={'excluded_complete_case':len(d)-len(sub),'itt':model_summary(fit,'treatment'),'first_stage':model_summary(stage,'treatment'),'iv':model_summary(iv,coverage),'mde_approx_80pct':float((norm.ppf(.975)+norm.ppf(.8))*fit.bse['treatment'])}
    return output

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--data-dir',type=Path,required=True); p.add_argument('--output',type=Path,required=True); a=p.parse_args()
    result=run(a.data_dir); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2)+'\n')
    print(f'Aggregate results written to {a.output}')
