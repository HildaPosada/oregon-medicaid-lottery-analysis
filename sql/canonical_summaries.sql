-- The Python pipeline joins the NBER ED and descriptive files in memory.
-- This independently checks descriptive aggregates on its in-memory SQLite table.
-- Censored visit counts contain missing values; AVG excludes them.
SELECT treatment, COUNT(*) AS participants,
       AVG(any_visit_ed) AS fraction_any_ed,
       AVG(num_visit_cens_ed) AS mean_censored_visits,
       COUNT(num_visit_cens_ed) AS observed_censored_counts
FROM ed
GROUP BY treatment
ORDER BY treatment;
