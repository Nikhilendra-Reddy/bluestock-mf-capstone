# Mutual Fund Analytics Platform

## Bluestock Capstone Project

An end-to-end Mutual Fund Analytics Platform developed using Python, SQL, SQLite, and Power BI to analyze mutual fund performance, investor behavior, SIP trends, portfolio risk, and market growth.

---

# Project Overview

The Mutual Fund Analytics Platform is designed to provide comprehensive insights into the mutual fund industry through data engineering, analytics, and business intelligence techniques.

The project processes multiple mutual fund datasets using an ETL pipeline, stores cleaned data in SQLite, performs advanced financial analysis, and visualizes results through interactive Power BI dashboards.

The platform helps analyze:

* Mutual Fund Performance
* Investor Behavior
* SIP Trends
* Portfolio Risk
* Industry Growth
* Fund Recommendations

---

# Project Objectives

* Build an automated ETL pipeline.
* Design a relational database using SQLite.
* Perform Exploratory Data Analysis (EDA).
* Calculate fund performance and risk metrics.
* Develop interactive Power BI dashboards.
* Implement advanced analytics models.
* Generate actionable investment insights.

---

# Tech Stack

### Programming & Analytics

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

### Database

* SQLite
* SQL

### Visualization

* Power BI

### Development Tools

* Jupyter Notebook
* Git
* GitHub

---

# Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/                  # Original downloaded datasets
│   ├── processed/            # Cleaned and transformed datasets
│   └── db/
│       └── bluestock_mf.db   # SQLite database
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_analysis.ipynb
│   ├── 04_performance_analytics.ipynb
│   └── 05_advanced_analytics.ipynb
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── live_nav_fetch.py
│   ├── compute_metrics.py
│   ├── recommender.py
│   └── run_pipeline.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── dashboard/
│   └── bluestock_mf.pbix
│
├── reports/
│   ├── Final_Report.pdf
│   └── Presentation.pptx
│
├── requirements.txt
│
└── README.md
```

---

# Datasets Used

The project utilizes multiple datasets covering different aspects of the mutual fund ecosystem.

| Dataset               | Description                                 |
| --------------------- | ------------------------------------------- |
| Fund Master           | Scheme details and fund information         |
| NAV History           | Historical Net Asset Value data             |
| AUM Data              | Assets Under Management statistics          |
| SIP Data              | Monthly SIP inflow information              |
| Investor Transactions | Investment and redemption records           |
| Portfolio Holdings    | Portfolio composition and sector allocation |
| Benchmark Data        | Market benchmark performance                |

---

# ETL Pipeline

The ETL pipeline consists of three stages:

## Extract

* Import raw CSV datasets.
* Validate source data.

## Transform

* Handle missing values.
* Remove duplicate records.
* Standardize formats.
* Create derived metrics.

## Load

* Store processed datasets.
* Load analytical tables into SQLite.
* Prepare data for dashboard consumption.

---

# Exploratory Data Analysis (EDA)

The analysis focused on understanding industry growth and investor behavior.

### Areas Analyzed

* AUM Growth Trends
* SIP Inflow Growth
* Category Performance
* Investor Demographics
* Portfolio Sector Allocation

### Key Insights

* Industry AUM showed strong growth.
* SIP participation increased significantly.
* Equity funds delivered higher returns with higher risk.
* Retail investor participation expanded steadily.

---

# Performance Analytics

The following financial metrics were calculated:

### CAGR

Measures annualized growth of a mutual fund.

### Sharpe Ratio

Measures return generated per unit of risk.

### Alpha

Measures fund performance relative to benchmark.

### Beta

Measures sensitivity to market movements.

### Sortino Ratio

Evaluates downside risk-adjusted returns.

### Maximum Drawdown

Measures the largest historical decline in fund value.

---

# Dashboard Overview

The Power BI dashboard consists of four interactive analytical pages.

## Industry Overview

* Total AUM
* SIP Inflows
* Investor Folios
* Active Schemes

## Fund Performance

* Risk vs Return Analysis
* Benchmark Comparison
* NAV Trends
* Fund Scorecard

## Investor Analytics

* State-wise Investments
* Transaction Analysis
* Age Group Analysis
* Monthly Trends

## SIP & Market Trends

* SIP Growth
* Market Comparison
* Category Inflows
* Top Performing Categories

---

# Advanced Analytics

Implemented advanced analytical techniques including:

* Value at Risk (VaR)
* Conditional Value at Risk (CVaR)
* Rolling 90-Day Sharpe Ratio
* Investor Cohort Analysis
* SIP Continuity Analysis
* Fund Recommendation System
* Portfolio Concentration Analysis (HHI)

---

# Results & Insights

### Key Findings

* Industry AUM increased significantly between 2022 and 2025.
* SIP inflows demonstrated consistent growth.
* Investor participation expanded across multiple states.
* Equity-oriented funds generated higher returns with higher volatility.
* Risk-adjusted metrics helped identify strong-performing funds.

### Recommendations

* Encourage long-term SIP investing.
* Maintain diversified portfolios.
* Evaluate funds using both return and risk metrics.
* Align investments with risk appetite.

---

# How to Run

## 1. Clone Repository

```bash
git clone <repository-url>
cd bluestock_mf_capstone
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Run ETL Pipeline

```bash
python scripts/etl_pipeline.py
```

## 4. Compute Performance Metrics

```bash
python scripts/compute_metrics.py
```

## 5. Run Fund Recommender

```bash
python scripts/recommender.py
```

## 6. Open Database

```text
data/db/bluestock_mf.db
```

## 7. Open Dashboard

```text
dashboard/bluestock_mf.pbix
```

Open the file using Microsoft Power BI Desktop.

---

# Future Enhancements

* Real-time NAV integration
* Machine Learning-based recommendations
* Portfolio optimization models
* Predictive analytics
* Cloud deployment

---

# Author

**Nikhilendra Reddy S**

Bluestock Mutual Fund Analytics Platform
Capstone Project | Data Analytics

---

# License

This project is developed for educational and portfolio purposes.
