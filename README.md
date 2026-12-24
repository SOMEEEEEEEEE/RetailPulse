

# RetailPulse – Retail Sales & Inventory Analytics

RetailPulse is an end-to-end retail analytics project built with Python, Pandas and Streamlit. It analyses sales performance and inventory availability across multiple stores, identifies stockout risks, and generates rule-based replenishment recommendations.

The project demonstrates a practical data analytics workflow, from data cleaning and validation to exploratory analysis, KPI reporting and interactive dashboard development.

## Project Objectives

- Analyse sales trends and category performance.
- Monitor inventory availability and stockout rates across stores.
- Identify products and stores with recurring stockout risks.
- Generate prioritised, rule-based replenishment recommendations.
- Highlight missing inventory records that require further review.

## Tech Stack

- **Python** – Data processing and analysis
- **Pandas** – Data cleaning, transformation and analysis
- **Jupyter Notebook** – Exploratory data analysis
- **Streamlit** – Interactive dashboard
- **Plotly** – Data visualisation
- **Git & GitHub** – Version control

## Project Structure

```text
RetailPulse/
├── data/
│   ├── raw/
│   ├── processed/
│   └── analysis/
├── docs/
│   ├── data_dictionary.md
│   ├── data_quality_report.md
│   ├── sales_analysis_findings.md
│   └── screenshots/
│       ├── sales_overview.png
│       ├── inventory_health.png
│       └── data_quality_overview.png
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_sales_analysis.ipynb
│   ├── 03_inventory_analysis.ipynb
│   └── 04_replenishment_analysis.ipynb
├── src/
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── check_data_quality.py
│   └── validate_data.py
├── app.py
├── requirements.txt
└── .gitignore
```

## Key Analysis & Results

### 1. Sales Performance

- Total revenue: **€6.04 million**
- Units sold: **1.53 million**
- Average selling price: **€3.94**
- Weekly revenue trends and growth analysis
- Revenue comparison across product categories and stores
- Promotion performance analysis

### 2. Inventory Health

Based on 406 inventory checks:

- Availability rate: **89.1%**
- Stockout rate: **10.9%**
- Missing data rate: **7.39%**

The analysis identifies store-level inventory risks and SKU-level stockout patterns.

### 3. Replenishment Recommendations

A rule-based risk scoring approach evaluates inventory records using:

- Latest stock status
- Number of repeated stockouts
- Historical stockout rate

Each store-SKU combination receives a risk score and priority classification: High, Medium or Low.

The analysis generates **96 recommendations** across 12 stores and 8 SKUs:

| Priority | Records |
|---|---:|
| High | 12 |
| Medium | 19 |
| Low | 65 |

Missing inventory statuses are flagged separately for review rather than being treated as confirmed in-stock or out-of-stock records.

### 4. Interactive Dashboard

The Streamlit dashboard provides:

- Sales Overview
- Weekly Sales Trend
- Category Performance
- Inventory Health KPIs
- Store Inventory Risk
- Inventory Data Quality by Store
- SKU Stockout Analysis
- Replenishment Data Quality Overview

### Dashboard Preview

**Sales Overview**

![Sales Overview](docs/screenshots/sales_overview.png)

**Inventory Health**

![Inventory Health](docs/screenshots/inventory_health.png)

**Data Quality Overview**

![Data Quality Overview](docs/screenshots/data_quality_overview.png)

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/SOMEEEEEEEEE/RetailPulse.git
cd RetailPulse
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Data & Methodology

This project uses synthetic retail datasets created for portfolio and analytical demonstration purposes. The data does not represent actual transactions or a real retailer.

The workflow includes:

1. Raw data inspection and quality checks.
2. Data cleaning and transformation.
3. Sales and inventory analysis.
4. KPI calculation and visualisation.
5. Rule-based replenishment prioritisation.
6. Data quality review and validation.

## Limitations & Future Improvements

- The datasets are synthetic and may not reflect real retail operating conditions.
- Replenishment recommendations are based on predefined business rules, not predictive machine learning.
- Inventory checks are snapshots and do not provide continuous stock-level visibility.
- Future improvements could include demand forecasting, automated replenishment calculations and integration with live inventory data.

---

**Project:** RetailPulse  
**Focus:** Retail Analytics | Data Analysis | Inventory Management | Business Intelligence

