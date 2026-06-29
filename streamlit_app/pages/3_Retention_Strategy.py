import streamlit as st
import pandas as pd
import plotly.express as px
from utils import DATA_FOLDER


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Retention Strategy",
    layout="wide"
)

st.title("🎯 Retention Strategy & ROI Analysis")
st.caption(
    "Customer Prioritization | Campaign Optimization | Financial Impact Assessment"
)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(
        DATA_FOLDER /"customer_retention_strategy.csv"
    )

df = load_data()

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.header("Filters")

priority_filter = st.sidebar.multiselect(
    "Priority Level",
    options=sorted(df["Priority_Level"].dropna().unique()),
    default=sorted(df["Priority_Level"].dropna().unique())
)

roi_filter = st.sidebar.multiselect(
    "ROI Category",
    options=sorted(df["ROI_Category"].dropna().unique()),
    default=sorted(df["ROI_Category"].dropna().unique())
)

action_filter = st.sidebar.multiselect(
    "Recommended Action",
    options=sorted(df["Recommended_Action"].dropna().unique()),
    default=sorted(df["Recommended_Action"].dropna().unique())
)

filtered_df = df[
    (df["Priority_Level"].isin(priority_filter))
    &
    (df["ROI_Category"].isin(roi_filter))
    &
    (df["Recommended_Action"].isin(action_filter))
]

# =====================================================
# KPI CALCULATIONS
# =====================================================

TARGET_THRESHOLD = 1000

campaign_df = filtered_df[
    (filtered_df["Priority_Level"] == "Critical Priority")
    &
    (filtered_df["Revenue_At_Risk"] > TARGET_THRESHOLD)
]

target_customers = len(campaign_df)

revenue_at_risk = (
    campaign_df["Revenue_At_Risk"].sum()
)

revenue_saved = (
    campaign_df["Expected_Revenue_Saved"].sum()
)

net_roi = (
    campaign_df["Net_ROI"].sum()
)

# =====================================================
# HELPER FUNCTION
# =====================================================

def format_currency(value):

    if abs(value) >= 1_000_000:
        return f"₹{value/1_000_000:.1f}M"

    elif abs(value) >= 1_000:
        return f"₹{value/1_000:.1f}K"

    else:
        return f"₹{value:.0f}"

# =====================================================
# KPI ROW
# =====================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Target Customers",
    f"{target_customers:,}"
)

c2.metric(
    "Revenue At Risk",
    format_currency(revenue_at_risk)
)

c3.metric(
    "Revenue Saved",
    format_currency(revenue_saved)
)

c4.metric(
    "Net ROI",
    format_currency(net_roi)
)

st.divider()

# =====================================================
# ROW 1
# =====================================================

col1, col2 = st.columns(2)

# -----------------------------------------------------
# Revenue Exposure by Priority Level
# -----------------------------------------------------

with col1:

    priority_revenue = (
        filtered_df
        .groupby("Priority_Level")["Revenue_At_Risk"]
        .sum()
        .reset_index()
    )

    fig1 = px.pie(
        priority_revenue,
        names="Priority_Level",
        values="Revenue_At_Risk",
        hole=0.55,
        title="Revenue Exposure by Priority Level"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# -----------------------------------------------------
# ROI Distribution
# -----------------------------------------------------

with col2:

    roi_dist = (
        filtered_df["ROI_Category"]
        .value_counts()
        .reset_index()
    )

    roi_dist.columns = [
        "ROI_Category",
        "Customers"
    ]

    fig2 = px.pie(
        roi_dist,
        names="ROI_Category",
        values="Customers",
        hole=0.55,
        title="Retention Campaign ROI Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# =====================================================
# ROW 2
# =====================================================

col3, col4 = st.columns(2)

# -----------------------------------------------------
# Recommended Action
# -----------------------------------------------------

with col3:

    action_df = (
        filtered_df
        .groupby("Recommended_Action")["Revenue_At_Risk"]
        .sum()
        .reset_index()
        .sort_values(
            "Revenue_At_Risk",
            ascending=False
        )
    )

    fig3 = px.bar(
        action_df,
        x="Revenue_At_Risk",
        y="Recommended_Action",
        orientation="h",
        title="Revenue at Risk by Recommended Action"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# -----------------------------------------------------
# Revenue by Priority
# -----------------------------------------------------

with col4:

    priority_df = (
        filtered_df
        .groupby("Priority_Level")["Revenue_At_Risk"]
        .sum()
        .reset_index()
        .sort_values(
            "Revenue_At_Risk",
            ascending=False
        )
    )

    fig4 = px.bar(
        priority_df,
        x="Priority_Level",
        y="Revenue_At_Risk",
        title="Revenue at Risk by Priority Level"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# =====================================================
# EXECUTIVE INSIGHTS
# =====================================================

st.divider()

top_priority = priority_df.iloc[0]["Priority_Level"]
top_action = action_df.iloc[0]["Recommended_Action"]

st.info(
    f"""
### Executive Insights

• Highest revenue exposure is concentrated in **{top_priority}** customers.

• The recommended intervention with the largest financial impact is **{top_action}**.

• Revenue at risk across the selected population is **{format_currency(revenue_at_risk)}**.

• Expected revenue recovery is **{format_currency(revenue_saved)}**.

• Current campaign ROI is **{format_currency(net_roi)}**.
"""
)