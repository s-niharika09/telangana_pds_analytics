# telangana_pds_analytics

## Project Overview

The Telangana Public Distribution System (PDS) Analytics Dashboard is an end-to-end Data Science project designed to analyze Fair Price Shop (FPS) performance, beneficiary distribution, transaction patterns, and operational risks across Telangana.

This project integrates transaction data, smart card records, and FPS location data to generate actionable insights using Data Analytics, Machine Learning, Geospatial Analysis, and Interactive Dashboards.

---

## Problem Statement

The Public Distribution System serves millions of beneficiaries across Telangana through Fair Price Shops (FPS). Monitoring FPS performance manually is challenging due to:

* Large transaction volumes
* Variations in beneficiary utilization
* Supply distribution inefficiencies
* Lack of real-time monitoring
* Difficulty identifying high-risk FPS shops

This project aims to provide a data-driven solution for identifying trends, anomalies, and risk factors across FPS shops.

---

## Objectives

* Analyze FPS transaction behavior
* Identify high-performing and under-performing FPS shops
* Detect unusual transaction patterns
* Cluster FPS shops based on operational characteristics
* Visualize geographical distribution of FPS shops
* Build an interactive dashboard for stakeholders
* Generate risk scores for FPS monitoring

---

## Dataset Information

### 1. Transaction Data

Contains monthly FPS transaction records including:

* District Information
* Office Information
* Shop Number
* Commodity Distribution
* Transaction Counts
* Transaction Volumes

### 2. Smart Card Data

Contains beneficiary card information:

* Card Types
* Beneficiary Counts
* Household Statistics
* Eligibility Information

### 3. FPS Location Data

Contains geospatial information:

* FPS Coordinates
* District Locations
* Administrative Details

---

## Data Processing Pipeline

### Step 1: Data Collection

* Imported multiple transaction CSV files
* Imported smart card datasets
* Imported FPS location datasets

### Step 2: Data Cleaning

* Removed duplicate records
* Handled missing values
* Standardized column names
* Fixed inconsistent data types
* Validated numerical fields

### Step 3: Data Integration

Merged:

Transaction Data
+
Smart Card Data
+
FPS Location Data

into a unified master dataset.

### Step 4: Feature Engineering

Created analytical features such as:

* Utilization Ratio
* Transaction Volatility
* Portability Volatility
* Average Monthly Transactions
* Beneficiary Density
* Risk Score
* Distribution Efficiency Metrics

---

## Exploratory Data Analysis (EDA)

Performed:

* District-wise analysis
* FPS-wise analysis
* Monthly trend analysis
* Beneficiary distribution analysis
* Commodity utilization analysis
* Outlier detection
* Correlation analysis

---

## Machine Learning

### Clustering

Implemented:

* K-Means Clustering
* DBSCAN Clustering

Used features:

* Transaction Volume
* Utilization Ratio
* Portability Ratio
* Volatility Measures

### Cluster Categories

* High Performance Shops
* Stable Shops
* Average Shops
* High Risk Shops

---

## Geospatial Analysis

Visualized FPS locations using latitude and longitude information.

Insights include:

* FPS distribution across districts
* Regional density patterns
* Cluster-wise geographical spread
* Identification of service concentration areas

---

## Dashboard Development

Built using:

* Streamlit
* Plotly
* Pandas

Dashboard Features:

### KPI Cards

* Total FPS Shops
* Total Transactions
* Average Utilization
* High-Risk Shops Count

### Interactive Filters

* District Selection
* Year Selection
* Month Selection
* Shop Selection

### Visualizations

* District-wise FPS Distribution
* Cluster Analysis
* Risk Analysis
* Monthly Trends
* Utilization Analysis
* Geospatial Maps

---

## Technology Stack

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* Plotly
* Streamlit
* Folium
* Matplotlib

### Tools

* Jupyter Notebook
* VS Code
* Git
* GitHub

---

## Project Structure

```text
telangana-pds-analytics-dashboard/
│
├── data/
│   ├── transactions/
│   ├── smartcards/
│   ├── fps_locations/
│
├── notebooks/
│   ├── project4_telangana_PDS_clustering.ipynb
│   
│
├── dashboard/
│   ├── app.py
│
├── outputs/
│   ├── maps/
│   ├── reports/
│   ├── charts/
│
├── requirements.txt
|__ README.md
```

---

## Key Insights

* Identified high-risk FPS shops using custom risk scoring.
* Discovered district-level utilization differences.
* Detected clusters of FPS shops with similar operational behavior.
* Visualized geographical service coverage across Telangana.
* Built an interactive decision-support dashboard.

---

## Future Enhancements

* Predictive demand forecasting
* Anomaly detection models
* Real-time dashboard integration
* Automated alerts for high-risk FPS shops
* Advanced geospatial hotspot analysis

---

## Author

**Sakiley Niharika**

Project Domain: Public Distribution System Analytics, Machine Learning, Data Visualization, and Geospatial Intelligenc.

```
```
