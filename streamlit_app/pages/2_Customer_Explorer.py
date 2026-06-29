import streamlit as st
import pandas as pd
import plotly.express as px
from utils import DATA_FOLDER


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Customer Segmentation",
    layout="wide"
)

st.title("👥 Customer Segmentation & Value Analysis")
st.caption("RFM Segmentation | Customer Lifetime Value Analytics")

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(
        DATA_FOLDER /"customer_value_risk_dataset.csv"
    )

df = load_data()

# =====================================================
# CREATE CLV SEGMENT
# =====================================================

if "CLV_Segment" not in df.columns:

    df["CLV_Segment"] = pd.qcut(
        df["CLV"],
        q=4,
        labels=[
            "Low Value",
            "Medium Value",
            "High Value",
            "Premium Value"
        ]
    )

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.header("Filters")

segment_filter = st.sidebar.multiselect(
    "Segment",
    options=sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

clv_filter = st.sidebar.multiselect(
    "CLV Segment",
    options=sorted(df["CLV_Segment"].dropna().unique()),
    default=sorted(df["CLV_Segment"].dropna().unique())
)

risk_filter = st.sidebar.multiselect(
    "Risk Level",
    options=sorted(df["Risk_Level"].dropna().unique()),
    default=sorted(df["Risk_Level"].dropna().unique())
)

filtered_df = df[
    (df["Segment"].isin(segment_filter))
    &
    (df["CLV_Segment"].isin(clv_filter))
    &
    (df["Risk_Level"].isin(risk_filter))
]

# =====================================================
# KPI CALCULATIONS
# =====================================================

champion_count = (
    filtered_df["Segment"]
    .eq("Champion")
    .sum()
)

loyal_count = (
    filtered_df["Segment"]
    .eq("Loyal Customer")
    .sum()
)

atrisk_count = (
    filtered_df["Segment"]
    .eq("At Risk")
    .sum()
)

avg_clv = filtered_df["CLV"].mean()

# =====================================================
# KPI ROW
# =====================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Champion Customers",
    f"{champion_count:,}"
)

c2.metric(
    "Loyal Customers",
    f"{loyal_count:,}"
)

c3.metric(
    "At Risk Customers",
    f"{atrisk_count:,}"
)

c4.metric(
    "Average CLV",
    f"₹{avg_clv:,.0f}"
)

st.divider()

# =====================================================
# ROW 1
# =====================================================

col1, col2 = st.columns(2)

with col1:

    segment_dist = (
        filtered_df["Segment"]
        .value_counts()
        .reset_index()
    )

    segment_dist.columns = [
        "Segment",
        "Customers"
    ]

    fig1 = px.pie(
        segment_dist,
        names="Segment",
        values="Customers",
        hole=0.55,
        title="Customer Distribution by RFM Segment"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with col2:

    clv_dist = (
        filtered_df["CLV_Segment"]
        .value_counts()
        .reset_index()
    )

    clv_dist.columns = [
        "CLV Segment",
        "Customers"
    ]

    fig2 = px.bar(
        clv_dist,
        x="CLV Segment",
        y="Customers",
        title="Customer Lifetime Value Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# ROW 2
# =====================================================

col3, col4 = st.columns(2)

with col3:

    revenue_seg = (
        filtered_df
        .groupby("Segment")["CLV"]
        .sum()
        .reset_index()
        .sort_values(
            "CLV",
            ascending=False
        )
    )

    fig3 = px.bar(
        revenue_seg,
        x="CLV",
        y="Segment",
        orientation="h",
        title="Revenue Contribution by Customer Segment"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

with col4:

    churn_seg = (
        filtered_df
        .groupby("Segment")["churn_probability"]
        .mean()
        .reset_index()
        .sort_values(
            "churn_probability",
            ascending=False
        )
    )

    fig4 = px.bar(
        churn_seg,
        x="Segment",
        y="churn_probability",
        title="Average Churn Probability by Segment"
    )

    fig4.update_yaxes(
        tickformat=".0%"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# =====================================================
# INSIGHT SECTION
# =====================================================

st.divider()

top_segment = revenue_seg.iloc[0]["Segment"]

st.info(
    f"""
    Key Insight:

    • Highest revenue contribution comes from **{top_segment}** customers.

    • Customer segments with higher average churn probability
      should be prioritized for retention initiatives.

    • CLV analysis highlights which customer groups create
      the most long-term business value.
    """
)