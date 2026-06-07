# SmartBI Analytics Platform

> **Full-Stack Business Intelligence & Analytics Platform** — Transforming raw business data into actionable insights through Machine Learning, predictive forecasting, and executive-grade reporting.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Reporting-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)

---

## Demo Screenshot

<img width="1920" height="1080" alt="Screenshot (474)" src="https://github.com/user-attachments/assets/0b298c3b-8113-4270-bfb0-31502446d749" />
<img width="1920" height="1080" alt="Screenshot (475)" src="https://github.com/user-attachments/assets/a6812187-35c0-4f20-a010-a8b83af0dc17" />
<img width="1920" height="1080" alt="Screenshot (476)" src="https://github.com/user-attachments/assets/f3e33180-717c-484a-b4d5-efbae2eeb395" />
<img width="1920" height="1080" alt="Screenshot (477)" src="https://github.com/user-attachments/assets/98aa2912-fdcf-48d4-b0d9-b9a3bdc2c659" />
<img width="1920" height="1080" alt="Screenshot (478)" src="https://github.com/user-attachments/assets/c93bd36d-3b0b-4f42-9abc-863aea11ebea" />











---



## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Machine Learning Models](#machine-learning-models)
- [Project Architecture](#project-architecture)
- [Project Structure](#project-structure)
- [Dataset](#dataset)
- [Technology Stack](#technology-stack)
- [Installation & Setup](#installation--setup)
- [Screenshots](#screenshots)
- [Business Outcomes](#business-outcomes)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Overview

Organizations generate massive volumes of transactional data every day. Extracting meaningful, decision-ready insights from this data is critical for strategic business management.

**SmartBI** is a full-stack Business Intelligence platform that combines advanced Machine Learning algorithms with interactive dashboards to help organizations:

- Monitor business performance in real time
- Segment customers by value and behavior
- Forecast future sales with ML-powered predictions
- Generate professional executive reports automatically
- Visualize complex data through Power BI and custom dashboards

> Built on **9,994 real-world sales transactions**, SmartBI provides production-ready analytics for data-driven decision-making.

---

## Key Features

### 📊 Executive Dashboard
| Feature | Description |
|---|---|
| Total Sales Monitoring | Real-time revenue tracking across all regions |
| Profit Analysis | Gross and net profit breakdowns by category |
| Customer Tracking | Active customer counts and acquisition trends |
| Order Statistics | Volume, frequency, and fulfillment metrics |
| KPI Monitoring | Configurable business performance indicators |

---

### 👥 Customer Analytics — K-Means Segmentation

Customers are automatically grouped into **3 intelligent segments** based on purchasing behavior:

| Segment | Description |
|---|---|
| 🏆 Premium Customers | High sales, high profit — priority retention targets |
| 📦 Regular Customers | Moderate engagement — growth and upsell opportunities |
| 💤 Low Value Customers | Low activity — re-engagement candidates |

Includes:
- Interactive cluster scatter plots
- Customer value distribution visualization
- Top customer leaderboard by revenue

---

### 📈 Sales Forecasting — Linear Regression

| Metric | Description |
|---|---|
| Historical Trend Analysis | Learns from past monthly sales patterns |
| Future Revenue Prediction | Projects upcoming period performance |
| Forecast Visualization | Clean chart overlaying actual vs. predicted |
| MAE | Mean Absolute Error — measures forecast accuracy |
| R² Score | Coefficient of determination — model fit quality |

---

### 💡 Business Insights Engine

Automatically surfaces:
- ✅ Best & worst performing regions
- ✅ Most & least profitable product categories
- ✅ Revenue trend summaries
- ✅ Actionable strategic recommendations

---

### 📄 PDF Report Generation

One-click downloadable executive reports containing:
- Executive Summary
- KPI Overview
- Sales Insights & Trends
- Customer Segmentation Analysis
- Forecast Summary
- Strategic Recommendations

---

### 📊 Power BI Integration

Four dedicated Power BI report pages:
- Executive Dashboard
- Sales Analytics
- Customer Analytics
- Forecast & Insights

---

## Machine Learning Models

### 1. K-Means Clustering — Customer Segmentation

```
Input Features:  Sales, Profit, Quantity
Algorithm:       K-Means (k=3)
Output Labels:   Premium | Regular | Low Value
```

### 2. Linear Regression — Sales Forecasting

```
Input:    Historical monthly aggregated sales data
Model:    Linear Regression (Scikit-Learn)
Output:   Future period revenue predictions
Metrics:  MAE, R² Score
```

---

## Project Architecture

```
Raw Data (superstore.csv)
        │
        ▼
  Data Cleaning & Validation
        │
        ▼
  Exploratory Data Analysis
        │
        ▼
  Feature Engineering
        │
   ┌────┴────┐
   ▼         ▼
Customer   Sales
Segment  Forecast
(K-Means) (LinReg)
   │         │
   └────┬────┘
        ▼
 Business Insights Engine
        │
   ┌────┴────┐
   ▼         ▼
Flask     PDF &
Dashboard PowerBI
```

---

## Project Structure

```
SmartBI/
│
├── analytics/
│   ├── data_loader.py          # Data ingestion & loading utilities
│   ├── data_cleaning.py        # Missing values, type casting, normalization
│   ├── eda.py                  # Exploratory data analysis
│   ├── clustering.py           # K-Means customer segmentation
│   ├── forecasting.py          # Linear regression sales forecasting
│   ├── dashboard_data.py       # KPI aggregation for dashboard
│   ├── insights.py             # Core business insights logic
│   ├── advanced_insights.py    # Extended strategic recommendations
│   └── report_generator.py     # ReportLab PDF generation
│
├── datasets/
│   ├── superstore.csv          # Raw source dataset (9,994 records)
│   ├── cleaned_superstore.csv  # Processed, model-ready dataset
│   ├── customer_segments.csv   # Segmentation output
│   └── sales_forecast.csv      # Forecasting output
│
├── reports/
│   ├── business_report.pdf     # Generated executive report
│   └── charts/                 # Matplotlib/Seaborn output charts
│
├── static/
│   ├── css/                    # Custom stylesheets
│   ├── charts/                 # Static chart images
│   └── powerbi/                # Embedded Power BI assets
│
├── templates/
│   ├── index.html              # Executive dashboard
│   ├── customers.html          # Customer analytics page
│   ├── forecast.html           # Sales forecasting page
│   └── insights.html           # Business insights page
│
├── app.py                      # Flask application entry point
├── requirements.txt            # Python dependencies
└── README.md
```

---

## Dataset

| Property | Detail |
|---|---|
| **Name** | Superstore Sales Dataset |
| **Records** | 9,994 sales transactions |
| **Key Attributes** | Sales, Profit, Quantity, Discount |
| **Dimensions** | Customer, Product, Region, Date |

---

## Technology Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.9+, Flask |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-Learn |
| **Visualization** | Matplotlib, Seaborn |
| **Frontend** | HTML5, CSS3, Bootstrap 5, Font Awesome |
| **Reporting** | ReportLab (PDF generation) |
| **Business Intelligence** | Microsoft Power BI |

---

## Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Git

---

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SmartBI-Analytics-Platform.git
cd SmartBI-Analytics-Platform
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

```
http://127.0.0.1:5000
```

---



---

## Business Outcomes

SmartBI empowers organizations to:

- 🎯 **Identify high-value customers** through intelligent segmentation
- 📊 **Monitor KPIs** with a live, centralized executive dashboard
- 🔮 **Predict future revenue** using ML-powered sales forecasting
- 💰 **Improve profitability** through regional and category insights
- 📋 **Generate executive reports** automatically in PDF format
- 🧭 **Support strategic decisions** with data-backed recommendations

---

## Future Enhancements

- [ ] User Authentication & Role-Based Access Control
- [ ] Real-Time Analytics with live data streams
- [ ] Interactive charts with drill-down capabilities
- [ ] Cloud Deployment (AWS / Azure / GCP)
- [ ] Advanced Forecasting (ARIMA, Prophet, LSTM)
- [ ] Automated Email Report Scheduling
- [ ] AI-Powered Natural Language Recommendations

---

## Author

** Garima Upadhyay **

*Software Engineering | Business Intelligence | Machine Learning*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/ayush-upadhyay-230015266/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat-square&logo=github)](https://github.com/A-yushupadhyay/)

---

## Project Highlights

| | |
|---|---|
| ✅ Full-Stack Analytics Platform | ✅ Machine Learning Integration |
| ✅ Executive BI Dashboard | ✅ Customer Segmentation (K-Means) |
| ✅ Sales Forecasting (Linear Regression) | ✅ Automated PDF Reports |
| ✅ Power BI Integration | ✅ Professional UI/UX (Bootstrap 5) |
| ✅ Industry-Oriented Architecture | ✅ 9,994 Record Dataset |

---

<div align="center">

⭐ **If you found this project useful, please consider giving it a star!** ⭐

</div>
