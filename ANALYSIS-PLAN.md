# Oregon Medicaid lottery: analysis plan

**Status:** Written before the data were inspected; the reanalysis has now been run. This is a reanalysis of an experiment conducted by others. The actual public-use file censors visit counts; see README for the resulting limitation.

## Question and comparison

Among eligible participants in the study's emergency-department analysis sample, did selection in the Oregon Medicaid lottery change emergency-department use during the study period? The primary comparison is by lottery selection, including people regardless of whether they actually enrolled (intent to treat). A separate instrumental-variable estimate asks about the effect of Medicaid coverage under the assumptions below.

## Hypotheses and outcomes, specified before inspecting the data

- Primary outcome: indicator for at least one emergency-department visit during the study period. Null: no intent-to-treat difference between lottery groups. Alternative: a difference in either direction.
- Secondary outcome: number of emergency-department visits per person, including people with zero visits. Null and alternative follow the same two-sided form.
- Report absolute differences, 95% confidence intervals, two-sided p values, and sample sizes. Describe the second outcome as secondary; do not equate statistical significance with policy importance.

## Planned checks and models

1. Use the NBER documentation and original replication files to identify the correct analysis sample, outcome periods, treatment assignment, household cluster ID, household-size strata, Medicaid coverage and permitted pre-lottery variables. Record exact variable names and definitions only after examining the codebook.
2. Describe missingness and baseline balance, including selection probability strata, without choosing controls based only on significance tests. Match the original sample and investigate exclusions.
3. Estimate intent-to-treat effects with household-size indicators and household-clustered standard errors. Include a separately labeled model with the corresponding pre-lottery outcome if documented, because the published study used this precision adjustment. Specify missing-data handling and compare sample sizes before interpreting results.
4. Estimate the first-stage effect of selection on coverage and a two-stage least-squares effect of coverage, using lottery selection as an instrument and the same strata and clustering. Interpret as a local effect for compliers only under relevance, independence conditional on design strata, exclusion and monotonicity assumptions; do not imply that assignment guarantees enrollment.
5. Calculate a design-based minimum detectable effect with stated alpha, target power, allocation, baseline outcome variance, household clustering and other explicit assumptions. It is a planning-style sensitivity calculation, not an observed effect or post-hoc power claim.
6. Independently cross-check descriptive summaries in SQL and compare estimates and sample construction against the original paper and supplied replication code. Document differences rather than tuning estimates to match.

## Published reference, not a new result

Taubman et al. report an emergency-department sample of 24,646 people. Among controls, 34.5% had at least one visit and the mean was 1.022 visits. The study reports estimated effects of Medicaid coverage of 7.0 percentage points on any visit and 0.408 visits per person. The study period was March 10, 2008 through September 30, 2009; the sample was limited to qualifying Portland-area postal codes. These are published study benchmarks, not project findings. The proposed 24.7-point first-stage benchmark and rough 1.7-point product require verification against the study's exact model and sample; neither is a target that analysis must match.

## Data access and publication

NBER states that downloading constitutes agreement to terms including no commercial use, no attempts to identify or contact subjects, and citation of the data. The requester agreed to the terms and the archive was downloaded into a private local workspace. Keep original files, participant-level extracts and credentials out of GitHub; check the terms before releasing any outputs or derivatives. A portfolio presentation is not automatically guaranteed to be noncommercial merely because it is on a personal website. Confirm intended use with NBER if uncertain.

Sources: [NBER data and terms, DOI 10.60592/rx0z-sp89](https://www.nber.org/research/data/oregon-health-insurance-experiment-data); [Taubman et al. (2014), DOI 10.1126/science.1246183](https://pubmed.ncbi.nlm.nih.gov/24385603/).
