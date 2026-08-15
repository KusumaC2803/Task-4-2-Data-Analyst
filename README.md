# Application Funnel Analysis

## Task 4 — Applications & Shortlisting

A Data Analyst project that analyzes the job application funnel from applications submitted through interview stages to offers.

## Objective

The objective is to understand where candidates drop out of the application process and identify areas where the application and screening process can be improved.

## Funnel

Applications Submitted
↓
First Round Interviews
↓
Second Round Interviews
↓
Offers

## Dataset

The project uses a public dataset containing 100,000 student job-search records and 20 fields.

The dataset contains application and interview progression information along with student, region, major, search platform and outcome attributes.

## Tools Used

- Python
- Pandas
- SQL
- SQLite
- Streamlit
- Plotly
- Git/GitHub

## Key Metrics

- Applications Submitted
- First Round Interviews
- Second Round Interviews
- Offers
- Application → First Round Conversion
- First → Second Round Conversion
- Second Round → Offer Conversion
- Overall Application → Offer Conversion

## Data Quality Checks

The analysis includes:

- Missing value checks
- Duplicate record checks
- Negative-value checks
- Funnel consistency checks
- Core field validation

Current validation results:

- Rows: 100,000
- Duplicate records: 0
- Missing values in core funnel fields: 0
- Invalid funnel relationships: 0

## Key Finding

The largest drop in the funnel occurs between submitted applications and first-round interviews.

The overall application-to-offer conversion is 0.64%.

This indicates that candidate screening, application quality or candidate-job matching should be investigated.

## Business Decision

The dashboard helps identify:

1. Where candidates are dropping from the funnel.
2. Which search platforms generate stronger outcomes.
3. How application outcomes differ by region.
4. How outcomes differ across major categories.
5. Which funnel stage requires further investigation.

## Dashboard

The Streamlit dashboard provides:

- Funnel KPIs
- Conversion rates
- Interactive filters
- Platform analysis
- Regional analysis
- Major-category analysis
- Data-quality checks
- Business insights

## Important Data Interpretation

The source dataset does not contain a separate company-shortlist event.

Therefore, first-round progression is used only as a shortlist-stage proxy for analysis. It is not represented as a direct company shortlist event.

This distinction is documented to avoid overstating what the source data actually measures.

## Evaluation Mapping

| Evaluation Parameter | Implementation |
|---|---|
| Core deliverable — 50 marks | Interactive application funnel dashboard |
| Real-data quality — 20 marks | 100,000-row dataset, SQL analysis and validation |
| Live verification — 15 marks | Working Streamlit dashboard and evidence screenshots |
| Dependency / edge cases — 15 marks | Missing values, duplicates, invalid funnel and consistency checks |
