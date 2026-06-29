import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="ROI Simulator",
    layout="wide"
)

st.title("🧮 Customer Retention ROI Simulator")

st.caption(
    "Campaign Optimization | Financial Impact Analysis | What-If Simulation"
)

# =====================================================
# BUSINESS ASSUMPTIONS
# =====================================================

AVG_REVENUE_AT_RISK = 1289

# =====================================================
# SIDEBAR INPUTS
# =====================================================

st.sidebar.header("Simulation Inputs")

success_rate = st.sidebar.slider(
    "Retention Success Rate (%)",
    10,
    100,
    40
)

campaign_cost = st.sidebar.slider(
    "Campaign Cost Per Customer (₹)",
    100,
    2000,
    500
)

target_customers = st.sidebar.slider(
    "Target Customers",
    50,
    1000,
    368
)

discount_pct = st.sidebar.slider(
    "Discount Percentage (%)",
    0,
    50,
    20
)

# =====================================================
# CALCULATIONS
# =====================================================

revenue_at_risk = (
    AVG_REVENUE_AT_RISK
    * target_customers
)

expected_revenue_saved = (
    revenue_at_risk
    * (success_rate / 100)
)

campaign_total_cost = (
    target_customers
    * campaign_cost
)

discount_cost = (
    expected_revenue_saved
    * (discount_pct / 100)
)

total_cost = (
    campaign_total_cost
    + discount_cost
)

net_roi = (
    expected_revenue_saved
    - total_cost
)

roi_pct = (
    net_roi / total_cost * 100
    if total_cost > 0
    else 0
)

breakeven_rate = (
    total_cost / revenue_at_risk * 100
)

# =====================================================
# FORMATTER
# =====================================================

def money(x):

    if abs(x) >= 1000000:
        return f"₹{x/1000000:.1f}M"

    if abs(x) >= 1000:
        return f"₹{x/1000:.1f}K"

    return f"₹{x:.0f}"

# =====================================================
# KPI ROW
# =====================================================

c1,c2,c3 = st.columns(3)

c1.metric(
    "Revenue At Risk",
    money(revenue_at_risk)
)

c2.metric(
    "Revenue Saved",
    money(expected_revenue_saved)
)

c3.metric(
    "Campaign Cost",
    money(total_cost)
)

c4,c5,c6 = st.columns(3)

c4.metric(
    "Net ROI",
    money(net_roi)
)

c5.metric(
    "ROI %",
    f"{roi_pct:.2f}%"
)

c6.metric(
    "Breakeven Success Rate",
    f"{breakeven_rate:.2f}%"
)

st.divider()

# =====================================================
# SENSITIVITY ANALYSIS
# =====================================================

rates = list(range(20, 65, 5))

results = []

for r in rates:

    saved = revenue_at_risk * (r / 100)

    discount = saved * (discount_pct / 100)

    total = campaign_total_cost + discount

    roi = saved - total

    results.append(
        [r, roi]
    )

sensitivity_df = pd.DataFrame(
    results,
    columns=[
        "Success Rate",
        "Net ROI"
    ]
)

fig = px.line(
    sensitivity_df,
    x="Success Rate",
    y="Net ROI",
    markers=True,
    title="Retention Campaign ROI Sensitivity Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# EXECUTIVE INSIGHTS
# =====================================================

st.divider()

if net_roi > 0:
    status = "Profitable"
else:
    status = "Not Profitable"

st.info(
    f"""
### Executive Insights

• Target customers selected: {target_customers}

• Revenue currently at risk: {money(revenue_at_risk)}

• Expected revenue recovery: {money(expected_revenue_saved)}

• Campaign ROI: {money(net_roi)}

• Breakeven success rate: {breakeven_rate:.2f}%

• Campaign status: **{status}**
"""
)