# Oregon Medicaid lottery and emergency visits

A noncommercial reanalysis of a published randomized experiment. It asks whether being selected for the chance to apply for Medicaid changed emergency-department (ED) use. The original experiment was conducted by the Oregon Health Insurance Experiment researchers, not by this project's author.

## Results at a glance

| Measure | Estimate | 95% confidence interval | p value |
|---|---:|---:|---:|
| Lottery selection: any ED visit (intent to treat) | +1.72 percentage points | +0.56 to +2.88 pp | 0.0037 |
| Lottery selection: ever enrolled in Medicaid (first stage) | +24.61 percentage points | +23.41 to +25.81 pp | <0.001 |
| Medicaid coverage: any ED visit (instrumental variables) | +6.97 percentage points | +2.29 to +11.65 pp | 0.0035 |
| Lottery selection: censored ED visits per person | +0.096 visits | +0.044 to +0.148 | <0.001 |
| Medicaid coverage: censored ED visits per person | +0.388 visits | +0.178 to +0.598 | <0.001 |

The any-visit sample includes 24,646 people (15,020 not selected and 9,626 selected). The count models use 24,615 complete cases: 24 have a missing study-period censored count, 12 have a missing pre-period censored count, and the sets overlap by five. The public count is censored, so it measures the published public-use outcome, not unrestricted visit totals. The original paper's unrestricted coverage effect was about 0.41 visits; our censored estimate should not be called an exact replication.

The unadjusted any-visit rates were 34.49% for controls and 34.14% for selected participants. The raw comparison does not account for different selection odds by household size. The experiment selected individuals but extended the opportunity to their households, making the household-size adjustment essential. Models use indicators for the number of household members on the list and the matching pre-lottery outcome; standard errors are clustered by household. Coverage is instrumented by lottery selection. The IV result is a local effect among people whose coverage changed because of selection, subject to relevance, conditional independence, exclusion and monotonicity assumptions.

An approximate 80% power, two-sided 5% detectable difference for the primary model is 1.66 percentage points, using its observed household-clustered standard error as a variance proxy. This is a sensitivity calculation with a normal approximation, not a pre-study power calculation or proof of power for other effects.

The published study reports 34.5% of controls had any visit, a 7.0-point IV effect, and 24,646 participants. The corresponding values above are consistent with those benchmarks. The published 1.022 control mean and 0.408 IV visit count use unrestricted counts, unavailable in this public dataset.

## Files and reproducibility

- [Analysis plan](ANALYSIS-PLAN.md) describes hypotheses written before inspecting the data.
- [Analysis script](src/run_analysis.py) reads the original Stata files locally, validates one-to-one merges, reports missingness and balance, and calculates clustered ITT and IV models. An in-memory SQLite query independently calculates descriptive summaries.
- [Dashboard](https://hildaposada.github.io/labs/oregon-medicaid/) presents the results without participant records.
- [SQL summary](sql/canonical_summaries.sql) shows the independent descriptive check.
- [Policy brief](POLICY-BRIEF.md) explains implications and limits.
- [Variable mapping](VARIABLES.md) records source codebook names and relevant definitions.

Download the archive from [NBER](https://www.nber.org/research/data/oregon-health-insurance-experiment-data), personally accept its terms, and extract it in a private location. It contains `OHIE_Public_Use_Files/OHIE_Data`. Install `requirements.txt`, then:

```sh
python src/run_analysis.py --data-dir /private/path/OHIE_Data --output /private/path/aggregate-results.json
python -m pytest -q
```

Never commit raw files or individual-level derivatives. The NBER agreement prohibits commercial use and attempts to identify or contact subjects, and requires citation. Use only for a noncommercial personal portfolio; consult NBER if the intended presentation's status is uncertain.

## Sources

- Oregon Health Insurance Experiment Public Use Data, [NBER, DOI 10.60592/rx0z-sp89](https://doi.org/10.60592/rx0z-sp89), including ED, descriptive and state-programs codebooks and Science replication scripts.
- Taubman SL et al. “Medicaid Increases Emergency-Department Use: Evidence from Oregon's Health Insurance Experiment.” *Science* 343 (2014): 263–268. [DOI 10.1126/science.1246183](https://doi.org/10.1126/science.1246183).
