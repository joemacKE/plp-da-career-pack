# Junior Data Analyst Interview Preparation

## Technical Questions

### 1. Explain a `LEFT JOIN` and when you use it instead of an `INNER JOIN`.
A `LEFT JOIN` returns **all rows from the left (primary) table** and matching rows from the right (lookup/secondary) table. Where no match exists in the right table, columns from the right table become `NULL`.
* **When to use it over an `INNER JOIN`:** Use a `LEFT JOIN` when you cannot afford to drop rows from your base population—for example, starting from `users` and joining `transactions` to calculate activation rates, identify zero-transaction users, or check total cohort size without silently excluding inactive accounts.

### 2. How do you handle missing data?
First, I audit *where* and *why* values are missing (whether a small fraction of rows, a broken pipeline field, or structurally non-applicable values) and check for non-numeric tokens or sentinel values.
* **Drop vs. Impute:** I drop rows when a primary/foreign key or critical metric (such as a missing/non-positive transaction amount) is invalid and cannot be reliably inferred. I impute (e.g., median for skewed distributions, mode or `"Unknown"` category for discrete fields) only when the missingness rate is small, domain logic supports it, and I document the rule in a cleaning log so downstream metrics remain transparent.

### 3. Mean versus median: when do you use each?
The **mean** is the arithmetic average across all values; the **median** is the middle value (`50th` percentile) when values are ordered.
* **When to use each:** Financial and transaction metrics—such as mobile-money transfer amounts or user spend—are typically **right-skewed** with large outliers. In skewed distributions, the median represents a *typical* user or transaction without being pulled upward by a few high-value outliers, while the mean remains useful when paired with volume totals (`SUM`) or when modeling total revenue/volume.

### 4. What does a p-value mean (and what does it *not* mean)?
Under a null hypothesis ($H_0$) of no effect or independence, the **p-value** is the probability of observing test results at least as extreme as the sample data **purely by random chance**.
* **Interpretation:** A p-value below the chosen significance level (such as $\alpha = 0.05$) gives statistical evidence against $H_0$. It does **not** measure the size or business importance of the effect (use an effect size like Cramér's $V$ or percentage-point spread and check sample size/practical impact), nor does it prove $H_0$ or $H_1$ is "true."

### 5. How would you investigate a sudden drop in sales?
1. **Verify data & tracking first:** Confirm no ingestion lag, duplicate/dropped events, status/currency changes, or filter/timezone bugs caused a reporting illusion.
2. **Segment to isolate the drop:** Break sales into `orders/transactions * average order/transaction value` and slice by date/hour, product/category, acquisition channel, region/county, and new vs. returning customers.
3. **Check funnel & external factors:** Inspect checkout/payment completion rates, failed attempts, promotions/pricing changes, stock/outage events, or seasonality before recommending a fix.

---

## Behavioural Questions (STAR Method)

### 1. Tell me about a data project where you had to clean messy data and ensure responsible handling.
* **Situation:** In my Track B mobile-money capstone (`PesaPap`), raw synthetic extracts (`4,000` users and `18,000` transactions) contained duplicate IDs, casing/whitespace inconsistencies, missing or non-positive amounts, transactions dated before user signup, and raw personal fields (`full_name`, `phone_number`).
* **Task:** Build a reliable cleaning workflow that preserved analytical integrity while complying with privacy expectations under Kenya's Data Protection Act, 2019.
* **Action:** I built a reusable Python cleaning function (`src/cleaning.py`) paired with a six-dimension audit and cleaning log, removed duplicates/invalid/pre-signup records, dropped direct PII columns, replaced `user_id` with a salted SHA-256 `user_hash`, and loaded clean tables into SQLite with foreign keys enforced.
* **Result:** Produced a reproducible SQLite database and audit trail with zero raw PII exposed in analytical tables or reports, giving downstream cohort, RFM, and KPI queries a trustworthy foundation.

### 2. Describe a time you had to explain technical findings to a non-technical stakeholder.
* **Situation:** While preparing stakeholder outputs for the `PesaPap` growth scenario, technical metrics like chi-square statistics, cohort offsets, and RFM quartile scores needed to translate into clear budget and retention choices for a non-technical growth lead.
* **Task:** Communicate what drove repeat usage and where to focus without overwhelming the audience with raw statistical jargon.
* **Action:** I paired a concise executive summary (`reports/executive_summary.md`) and filterable workbook (`reports/stakeholder_summary.xlsx`) with visual charts and plain-language takeaways—linking repeat-transaction rates, segment value shares, and statistical vs. practical significance directly to concrete actions like Day 1–14 onboarding nudges and channel CPA checks.
* **Result:** Enabled a non-technical reader to scan headline KPIs, understand key trade-offs and limitations quickly, and map each finding to a specific growth action.