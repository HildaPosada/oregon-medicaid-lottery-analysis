# Documented fields

The names and descriptions below were checked against NBER's accompanying ED, descriptive and state-programs codebooks and the Science replication scripts. `person_id` is a scrambled merge key; it and `household_id` remain private.

| File | Field | Meaning |
|---|---|---|
| ED | sample_ed | Resides in an ED study ZIP-code area |
| ED | any_visit_ed, any_visit_pre_ed | Any ED visit in the study period and pre-randomization |
| ED | num_visit_cens_ed, num_visit_pre_cens_ed | Censored visit counts during study and pre-randomization |
| Descriptive | treatment | Selected in the lottery |
| Descriptive | numhh_list | Household members on the lottery list |
| Descriptive | household_id, person_id | Scrambled household and person identifiers |
| Descriptive | birthyear_list, female_list, english_list, self_list, first_day_list, have_phone_list, pobox_list | Pre-lottery list variables used for balance checks |
| State programs | ohp_all_ever_firstn_30sep2009 | Ever enrolled in Medicaid from March 10, 2008 to September 30, 2009 |

In the ED codebook 24 study-period counts and 12 pre-period counts are missing. Models use complete cases for the relevant outcome and control, with exclusions reported. The primary binary outcome and its baseline control are complete.
