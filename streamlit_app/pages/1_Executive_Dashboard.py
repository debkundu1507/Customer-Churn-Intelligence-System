import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from utils import DATA_FOLDER


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Executive Overview",
    layout="wide"
)

st.title("📊 Executive Overview")
st.caption("Telecom Customer Churn Intelligence Dashboard")

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    customer_df = pd.read_csv(
        DATA_FOLDER / "customer_retention_strategy.csv"
    )

    campaign_df = pd.read_csv(
        DATA_FOLDER / "optimized_retention_strategy.csv"
    )

    return customer_df, campaign_df


df, campaign_df = load_data()

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.header("Filters")

contract_filter = st.sidebar.multiselect(
    "Contract",
    options=sorted(df["Contract"].dropna().unique()),
    default=sorted(df["Contract"].dropna().unique())
)

internet_filter = st.sidebar.multiselect(
    "Internet Service",
    options=sorted(df["InternetService"].dropna().unique()),
    default=sorted(df["InternetService"].dropna().unique())
)

segment_filter = st.sidebar.multiselect(
    "Segment",
    options=sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

filtered_df = df[
    (df["Contract"].isin(contract_filter))
    &
    (df["InternetService"].isin(internet_filter))
    &
    (df["Segment"].isin(segment_filter))
]

# =====================================================
# KPI CALCULATIONS
# =====================================================

total_customers = len(filtered_df)

churn_rate = (
    (filtered_df["Churn"] == "Yes").mean()
    * 100
)

revenue_at_risk = campaign_df["Revenue_At_Risk"].sum()

revenue_saved = campaign_df["Expected_Revenue_Saved"].sum()

net_roi = campaign_df["Net_ROI"].sum()

high_risk_customers = (
    filtered_df["Risk_Level"]
    .eq("High Risk")
    .sum()
)

campaign_customers = len(campaign_df)

roi_pct = (
    (
        campaign_df["Net_ROI"].sum()
        /
        campaign_df["Estimated_Retention_Cost"].sum()
    ) * 100
)

# =====================================================
# KPI ROW
# =====================================================

c1,c2,c3,c4,c5,c6,c7 = st.columns(7)

c1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c2.metric(
    "Churn Rate",
    f"{churn_rate:.1f}%"
)

c3.metric(
    "Revenue At Risk",
    f"₹{revenue_at_risk:,.0f}"
)

c4.metric(
    "Revenue Saved",
    f"₹{revenue_saved:,.0f}"
)

def format_currency(value):
    if abs(value) >= 1000000:
        return f"₹{value/1000000:.1f}M"
    elif abs(value) >= 1000:
        return f"₹{value/1000:.1f}K"
    return f"₹{value:.0f}"

c5.metric(
    "Net ROI",
    format_currency(net_roi)
)

c6.metric(
    "High Risk Customers",
    f"{high_risk_customers:,}"
)

c7.metric(
    "Campaign Customers",
    f"{campaign_customers:,}"
)

st.divider()

# =====================================================
# TENURE BAND
# =====================================================

filtered_df["Tenure Band"] = pd.cut(
    filtered_df["tenure"],
    bins=[0, 12, 24, 48, 1000],
    labels=[
        "0-12 Months",
        "12-24 Months",
        "24-48 Months",
        "48+ Months"
    ]
)

# =====================================================
# ROW 2
# =====================================================

col1, col2 = st.columns(2)

with col1:

    contract_chart = px.histogram(
        filtered_df,
        x="Contract",
        color="Churn",
        barmode="group",
        title="Churn by Contract Type"
    )

    st.plotly_chart(
        contract_chart,
        use_container_width=True
    )

with col2:

    internet_chart = px.histogram(
        filtered_df,
        x="InternetService",
        color="Churn",
        barmode="group",
        title="Churn by Internet Service"
    )

    st.plotly_chart(
        internet_chart,
        use_container_width=True
    )

# =====================================================
# ROW 3
# =====================================================

col3, col4 = st.columns(2)

with col3:

    tenure_df = (
        filtered_df
        .groupby(
            ["Tenure Band", "Churn"]
        )
        .size()
        .reset_index(name="Customers")
    )

    tenure_chart = px.line(
        tenure_df,
        x="Tenure Band",
        y="Customers",
        color="Churn",
        markers=True,
        title="Customer Churn Across Tenure Bands"
    )

    st.plotly_chart(
        tenure_chart,
        use_container_width=True
    )

with col4:

    risk_chart = px.pie(
        filtered_df,
        names="Risk_Level",
        hole=0.55,
        title="Customer Risk Distribution"
    )

    st.plotly_chart(
        risk_chart,
        use_container_width=True
    )