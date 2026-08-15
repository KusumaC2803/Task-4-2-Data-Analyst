import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(
    page_title="Application Funnel Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Application Funnel Analysis")
st.caption("Task 4 — Applications & Shortlisting | Data Analyst")

# -----------------------------
# Load data
# -----------------------------
DATA_FILE = "data/applications_clean.csv"

df = pd.read_csv(DATA_FILE)

# -----------------------------
# SQLite connection
# -----------------------------
conn = sqlite3.connect(":memory:")
df.to_sql("applications", conn, index=False, if_exists="replace")

# -----------------------------
# Filters
# -----------------------------
st.sidebar.header("Filters")

platforms = ["All"] + sorted(
    df["Primary_Search_Platform"].dropna().unique().tolist()
)

regions = ["All"] + sorted(
    df["Region"].dropna().unique().tolist()
)

majors = ["All"] + sorted(
    df["Major_Category"].dropna().unique().tolist()
)

selected_platform = st.sidebar.selectbox(
    "Search Platform",
    platforms
)

selected_region = st.sidebar.selectbox(
    "Region",
    regions
)

selected_major = st.sidebar.selectbox(
    "Major Category",
    majors
)

# -----------------------------
# Apply filters
# -----------------------------
filtered_df = df.copy()

if selected_platform != "All":
    filtered_df = filtered_df[
        filtered_df["Primary_Search_Platform"] == selected_platform
    ]

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_major != "All":
    filtered_df = filtered_df[
        filtered_df["Major_Category"] == selected_major
    ]

# -----------------------------
# Load filtered data into SQL
# -----------------------------
filtered_df.to_sql(
    "filtered_applications",
    conn,
    index=False,
    if_exists="replace"
)

# -----------------------------
# SQL funnel query
# -----------------------------
funnel_query = """
SELECT
    SUM(Applications_Submitted) AS applications_submitted,
    SUM(First_Round_Interviews) AS first_round_interviews,
    SUM(Second_Round_Interviews) AS second_round_interviews,
    SUM(Offer_Received) AS offers
FROM filtered_applications
"""

funnel = pd.read_sql_query(funnel_query, conn).iloc[0]

applications = int(funnel["applications_submitted"])
first_round = int(funnel["first_round_interviews"])
second_round = int(funnel["second_round_interviews"])
offers = int(funnel["offers"])

# -----------------------------
# Conversion rates
# -----------------------------
submit_to_first = (
    first_round / applications * 100
    if applications > 0 else 0
)

first_to_second = (
    second_round / first_round * 100
    if first_round > 0 else 0
)

second_to_offer = (
    offers / second_round * 100
    if second_round > 0 else 0
)

overall_conversion = (
    offers / applications * 100
    if applications > 0 else 0
)

# -----------------------------
# KPI cards
# -----------------------------
st.subheader("Application Funnel")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Applications Submitted",
    f"{applications:,}"
)

col2.metric(
    "First Round",
    f"{first_round:,}"
)

col3.metric(
    "Second Round",
    f"{second_round:,}"
)

col4.metric(
    "Offers",
    f"{offers:,}"
)

# -----------------------------
# Conversion metrics
# -----------------------------
st.subheader("Conversion Rates")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Submit → First Round",
    f"{submit_to_first:.2f}%"
)

c2.metric(
    "First → Second Round",
    f"{first_to_second:.2f}%"
)

c3.metric(
    "Second Round → Offer",
    f"{second_to_offer:.2f}%"
)

c4.metric(
    "Overall Offer Conversion",
    f"{overall_conversion:.2f}%"
)

# -----------------------------
# Funnel chart
# -----------------------------
st.subheader("Application Funnel")

funnel_data = pd.DataFrame({
    "Stage": [
        "Applications Submitted",
        "First Round",
        "Second Round",
        "Offers"
    ],
    "Count": [
        applications,
        first_round,
        second_round,
        offers
    ]
})

fig = px.funnel(
    funnel_data,
    x="Count",
    y="Stage",
    title="Application Progression"
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# Platform analysis
# -----------------------------
st.subheader("Application Performance by Search Platform")

platform_query = """
SELECT
    Primary_Search_Platform,
    SUM(Applications_Submitted) AS applications,
    SUM(First_Round_Interviews) AS first_round,
    SUM(Second_Round_Interviews) AS second_round,
    SUM(Offer_Received) AS offers
FROM filtered_applications
GROUP BY Primary_Search_Platform
ORDER BY applications DESC
"""

platform_df = pd.read_sql_query(platform_query, conn)

if not platform_df.empty:
    platform_df["offer_conversion_pct"] = (
        platform_df["offers"] /
        platform_df["applications"] * 100
    ).round(2)

    st.dataframe(
        platform_df,
        use_container_width=True,
        hide_index=True
    )

    platform_chart = px.bar(
        platform_df,
        x="Primary_Search_Platform",
        y="offers",
        title="Offers by Search Platform"
    )

    st.plotly_chart(
        platform_chart,
        use_container_width=True
    )

# -----------------------------
# Region analysis
# -----------------------------
st.subheader("Application Performance by Region")

region_query = """
SELECT
    Region,
    SUM(Applications_Submitted) AS applications,
    SUM(First_Round_Interviews) AS first_round,
    SUM(Second_Round_Interviews) AS second_round,
    SUM(Offer_Received) AS offers
FROM filtered_applications
GROUP BY Region
ORDER BY applications DESC
"""

region_df = pd.read_sql_query(region_query, conn)

if not region_df.empty:
    region_df["offer_conversion_pct"] = (
        region_df["offers"] /
        region_df["applications"] * 100
    ).round(2)

    st.dataframe(
        region_df,
        use_container_width=True,
        hide_index=True
    )

# -----------------------------
# Major category analysis
# -----------------------------
st.subheader("Application Performance by Major Category")

major_query = """
SELECT
    Major_Category,
    SUM(Applications_Submitted) AS applications,
    SUM(First_Round_Interviews) AS first_round,
    SUM(Second_Round_Interviews) AS second_round,
    SUM(Offer_Received) AS offers
FROM filtered_applications
GROUP BY Major_Category
ORDER BY applications DESC
"""

major_df = pd.read_sql_query(major_query, conn)

if not major_df.empty:
    major_df["offer_conversion_pct"] = (
        major_df["offers"] /
        major_df["applications"] * 100
    ).round(2)

    st.dataframe(
        major_df,
        use_container_width=True,
        hide_index=True
    )

# -----------------------------
# Data quality section
# -----------------------------
st.subheader("Data Quality Checks")

duplicate_count = int(df.duplicated().sum())

missing_core = int(
    df[
        [
            "Student_ID",
            "Applications_Submitted",
            "First_Round_Interviews",
            "Second_Round_Interviews",
            "Offer_Received"
        ]
    ].isnull().sum().sum()
)

invalid_first = int(
    (df["First_Round_Interviews"] >
     df["Applications_Submitted"]).sum()
)

invalid_second = int(
    (df["Second_Round_Interviews"] >
     df["First_Round_Interviews"]).sum()
)

invalid_offer = int(
    (df["Offer_Received"] >
     df["Second_Round_Interviews"]).sum()
)

q1, q2, q3, q4 = st.columns(4)

q1.metric("Rows", f"{len(df):,}")
q2.metric("Duplicates", duplicate_count)
q3.metric("Core Missing Values", missing_core)
q4.metric("Invalid Funnel Records",
          invalid_first + invalid_second + invalid_offer)

# -----------------------------
# Business insight
# -----------------------------
st.subheader("Business Insight")

if submit_to_first < first_to_second and submit_to_first < second_to_offer:
    st.info(
        f"The largest funnel drop occurs between applications and "
        f"first-round interviews. Only {submit_to_first:.2f}% of submitted "
        f"applications progress to the first round. This suggests that "
        f"candidate screening, application quality, or job-candidate "
        f"matching should be investigated."
    )
else:
    st.info(
        "The funnel shows different conversion levels across stages. "
        "The stage with the lowest conversion rate should be reviewed "
        "for possible process or candidate-matching issues."
    )

st.caption(
    "Note: The source dataset does not contain a separate company-shortlist "
    "event. First-round progression is therefore used as a shortlist-stage "
    "proxy and is clearly documented rather than treated as a direct "
    "shortlist event."
)

conn.close()