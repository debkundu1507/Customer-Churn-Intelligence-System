# 📊 Customer Churn Intelligence System with RFM Segmentation & Retention ROI Engine

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?logo=streamlit)](https://customer-churn-intelligence-systemgit-8vqsu64gcphhkcwqhwvmsb.streamlit.app/)

An end-to-end customer analytics solution that combines Machine Learning, Customer Lifetime Value (CLV), RFM Segmentation, Power BI, Streamlit, SQL, and Excel to predict customer churn, prioritize retention efforts, and optimize campaign ROI.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)
![SQL](https://img.shields.io/badge/SQL-MySQL-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-red)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-success)

## 🔗 Quick Links

- 🚀 Live Demo: https://customer-churn-intelligence-systemgit-8vqsu64gcphhkcwqhwvmsb.streamlit.app/
- 📂 GitHub Repository: https://github.com/debkundu1507/Customer-Churn-Intelligence-System

## Project Overview

This project addresses customer churn in the telecom industry by integrating predictive analytics with business decision-making.

The platform combines:

- Churn Prediction using XGBoost
- Customer Lifetime Value (CLV)
- RFM Segmentation
- Customer Prioritization
- Retention Recommendation Engine
- ROI & Breakeven Analysis
- Executive Dashboards
- Interactive Streamlit Web Application

Dataset Size:
- 7,032 telecom customers

## Business Problem

Telecom companies lose substantial revenue due to customer churn.

Traditional churn prediction identifies customers likely to leave but does not answer:

- Which customers should be prioritized?
- How much revenue is at risk?
- Which retention strategy is financially viable?
- Will the campaign generate positive ROI?

This project addresses these questions through an integrated analytics platform.

![Architecture](reports/screenshots/architecture.png)

## Key Features

✔ Customer Churn Prediction

✔ RFM Segmentation

✔ Customer Lifetime Value Analysis

✔ Revenue at Risk Estimation

✔ Customer Prioritization Engine

✔ Retention Recommendation Engine

✔ ROI Analysis

✔ Breakeven Analysis

✔ Power BI Dashboard

✔ Streamlit Web Application

## Tech Stack

### Languages

Python

SQL

### Machine Learning

XGBoost

Scikit-learn

SHAP

### Data Analysis

Pandas

NumPy

### Visualization

Power BI

Plotly

Streamlit

Excel

### Database

MySQL

### Version Control

Git & GitHub

## Machine Learning Pipeline & Business Impact 

| Component           | Details                                      |
| ------------------- | -------------------------------------------- |
| Model               | XGBoost Classifier                           |
| Dataset             | 7,032 Telecom Customers                      |
| Feature Engineering | RFM, CLV, Revenue at Risk, Churn Probability |
| Explainability      | SHAP                                         |
| ROC-AUC             | **0.8288**                                   |

### Business Impact

| Metric                    |      Value |
| ------------------------- | ---------: |
| Customers Analysed        |  **7,032** |
| Target Customers          |    **368** |
| Revenue at Risk           | **₹4.75L** |
| Expected Revenue Saved    | **₹1.90L** |
| Estimated ROI             |  **3.19%** |
| Breakeven Success Rate    | **38.76%** |
| Estimated Churn Reduction |    **40%** |



## Workflow

![Workflow](reports/screenshots/workflow.png)

## Dashboard Showcase

### Executive Overview

![Executive Overview](reports/screenshots/powerbi_page1.png)

Highlights:

- Customer Churn KPIs
- Contract Analysis
- Internet Service Analysis
- Tenure Analysis
- Customer Risk Distribution

### Customer Segmentation

![Customer Segmentation](reports/screenshots/powerbi_page2.png)

Highlights:

- RFM Segmentation

- Customer Lifetime Value

- Revenue Contribution

- Churn Probability

### Retention Strategy

![Retention Strategy](reports/screenshots/powerbi_page3.png)

Highlights:

- Priority Customers

- Revenue at Risk

- ROI Distribution

- Recommended Actions

- Campaign Optimization

## Streamlit Application

### Streamlit Home
![Streamlit Home](reports/screenshots/streamlit_home.png)

![Streamlit Home](reports/screenshots/streamlit_home_1.png)

### Executive Dashboard

![Executive Dashboard](reports/screenshots/streamlit_dashboard.png)

![Executive Dashboard](reports/screenshots/streamlit_dashboard_1.png)

### Customer Segmentation

![Customer Segmentation](reports/screenshots/streamlit_segmentation.png)

![Customer Segmentation](reports/screenshots/streamlit_segmentation_1.png)

### Retention Strategy

![Retention Strategy](reports/screenshots/streamlit_retention.png)

![Retention Strategy](reports/screenshots/streamlit_retention_1.png)

### ROI Simulator

![ROI Simulator](reports/screenshots/streamlit_roi.png)

![ROI Simulator](reports/screenshots/streamlit_roi_1.png)

## Excel Simulator

![Excel Dashboard](reports/screenshots/excel_roi_dashboard.png)

Interactive What-if Analysis

Scenario Planning

Breakeven Analysis

ROI Optimization

## Project Structure

```text
Customer_Churn_Intelligence_System/
│
├── 📁 data
├── 📁 excel
├── 📁 models
├── 📁 notebooks
├── 📁 powerbi
├── 📁 reports
├── 📁 sql
├── 📁 src
├── 📁 streamlit_app
├── 📄 README.md
└── 📄 requirements.txt
```

## Installation

git clone ...

pip install -r requirements.txt

streamlit run app.py

## Future Enhancements

- Real-time prediction API
- Automated retraining pipeline
- Cloud database integration
- Email campaign automation
- Customer 360 dashboard

## Author

Debjeet Kundu

B.Tech Information Technology

Data Analyst | Data Science Enthusiast

Email:- kundurupam07@gmail.com