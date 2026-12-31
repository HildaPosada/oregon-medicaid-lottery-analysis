"""Synthetic-data teaching helpers used by the unit tests.

The actual, codebook-mapped NBER analysis is in run_analysis.py.
These helpers assume complete counts and are not suitable for the censored NBER data.
"""
import pandas as pd
import statsmodels.formula.api as smf
from linearmodels.iv import IV2SLS

REQUIRED = ('assignment', 'covered', 'any_ed', 'visits', 'household_size', 'household_id')

def validate_frame(frame):
    missing = set(REQUIRED) - set(frame.columns)
    if missing:
        raise ValueError(f'Missing canonical fields: {sorted(missing)}')
    if frame[list(REQUIRED)].isna().any().any():
        raise ValueError('Missing values must be investigated; no automatic row deletion is allowed')
    for name in ('assignment', 'covered', 'any_ed'):
        if not frame[name].isin([0, 1]).all():
            raise ValueError(f'{name} must be binary')
    if set(frame.assignment.unique()) != {0, 1}:
        raise ValueError('Both lottery groups must be present')
    if (frame.visits < 0).any() or (frame.household_size < 1).any():
        raise ValueError('Invalid visits or household size')
    if not (frame.any_ed == (frame.visits > 0).astype(int)).all():
        raise ValueError('Any-visit indicator does not agree with visit counts')
    if frame.groupby('household_id').assignment.nunique().gt(1).any():
        raise ValueError('Assignment varies within household; check cluster definition')
    if frame.household_id.nunique() < 2:
        raise ValueError('At least two households are required for clustered inference')
    return frame.copy()

def intent_to_treat(frame, outcome, pre_outcome=None):
    d = validate_frame(frame)
    if outcome not in ('any_ed', 'visits', 'covered'):
        raise ValueError('Unrecognized outcome')
    if pre_outcome is not None:
        if pre_outcome not in d or d[pre_outcome].isna().any():
            raise ValueError('Pre-period outcome missing or incomplete')
        if pre_outcome not in ('pre_any_ed', 'pre_visits'):
            raise ValueError('Unrecognized pre-period outcome')
    formula = f'{outcome} ~ assignment + C(household_size)'
    if pre_outcome:
        formula += f' + {pre_outcome}'
    return smf.ols(formula, data=d, missing='raise').fit(cov_type='cluster', cov_kwds={'groups':d.household_id})

def coverage_iv(frame, outcome, pre_outcome=None):
    d = validate_frame(frame)
    if outcome not in ('any_ed', 'visits'):
        raise ValueError('Unrecognized outcome')
    if pre_outcome is not None:
        if pre_outcome not in ('pre_any_ed', 'pre_visits') or pre_outcome not in d or d[pre_outcome].isna().any():
            raise ValueError('Pre-period outcome missing or unrecognized')
    controls = '1 + C(household_size)' + (f' + {pre_outcome}' if pre_outcome else '')
    model = IV2SLS.from_formula(f'{outcome} ~ {controls} + [covered ~ assignment]', data=d)
    return model.fit(cov_type='clustered', clusters=d.household_id, debiased=True)
