import streamlit as st
import pandas as pd
from utils import DATA_FOLDER

from pathlib import Path
st.write("Current Working Directory:", Path.cwd())
st.write("Utils file:", Path(__file__).resolve())
st.write("DATA_FOLDER:", DATA_FOLDER)
st.write("DATA_FOLDER exists:", DATA_FOLDER.exists())
st.write("CSV exists:", (DATA_FOLDER / "customer_value_risk_dataset.csv").exists())

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Churn Intelligence Platform",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv(
        DATA_FOLDER / "customer_value_risk_dataset.csv"
    )

df = load_data()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 Customer Churn Intelligence Platform")

st.markdown(
    """
    ### End-to-End Telecom Customer Analytics Solution
    
    This platform integrates:
    
    - Churn Prediction (XGBoost)
    - RFM Customer Segmentation
    - Customer Lifetime Value (CLV) Analytics
    - Retention Recommendation Engine
    - Campaign ROI Optimization
    
    """
)

# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Customers",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Average CLV",
        f"₹{df['CLV'].mean():,.0f}"
    )

with col3:
    st.metric(
        "Revenue At Risk",
        "₹17.2L"
    )

with col4:
    st.metric(
        "ML Model",
        "XGBoost"
    )

# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

st.markdown("---")

st.subheader("Project Overview")

st.write(
    """
    This Customer Churn Intelligence Platform was developed
    using telecom customer data containing 7,032 customers.

    The solution combines machine learning, customer
    segmentation, customer lifetime value modeling,
    retention strategy optimization, and campaign ROI
    analytics to support data-driven decision making.
    """
)

# --------------------------------------------------
# FEATURES
# --------------------------------------------------

st.markdown("---")

st.subheader("Platform Features")

feature1, feature2 = st.columns(2)

with feature1:
    st.markdown(
        """
        ✅ Churn Prediction
        
        ✅ SHAP Explainability
        
        ✅ Customer Lifetime Value Analysis
        
        ✅ Revenue At Risk Estimation
        """
    )

with feature2:
    st.markdown(
        """
        ✅ RFM Segmentation
        
        ✅ Retention Strategy Engine
        
        ✅ ROI Optimization
        
        ✅ Breakeven Analysis
        """
    )

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

st.markdown("---")

st.info(
    """
    Use the left sidebar to navigate through:

    • Executive Dashboard

    • Customer Segmentation

    • Retention Strategy

    • ROI Simulator
    """
)