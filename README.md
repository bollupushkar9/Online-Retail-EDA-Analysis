# Online Retail Sales Analysis and Exploratory Data Analysis (EDA)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/) [![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/) [![NumPy](https://img.shields.io/badge/NumPy-1.x-013243?logo=numpy&logoColor=white)](https://numpy.org/) [![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)](https://matplotlib.org/) [![Seaborn](https://img.shields.io/badge/Seaborn-0.12%2B-4C72B0)](https://seaborn.pydata.org/)

A reproducible, portfolio-ready analysis of the official **Online Retail** transaction dataset from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail). The project follows an end-to-end analytics workflow: download, inspect, clean, engineer features, explore sales and customer behavior, visualize trends, and produce evidence-based recommendations.

> **Important:** The dataset contains historical transactions from a UK-based online retailer between 1 December 2010 and 9 December 2011. Findings describe this dataset and period only. Revenue is sales value, not profit.

## Business problem

A retailer needs to understand sales performance, product demand, customer purchasing activity, and geographic contribution. This project answers: Which countries and products generate the most revenue? How do sales change by month? What data quality issues affect interpretation? What operational and marketing actions could be considered?

## Dataset

- **Source:** Chen, D. (2015). Online Retail. UCI Machine Learning Repository. DOI: [10.24432/C5BW33](https://doi.org/10.24432/C5BW33).
- **Official page:** https://archive.ics.uci.edu/dataset/352/online+retail
- **Size:** 541,909 transaction lines and eight variables according to UCI.
- **Coverage:** 1 December 2010 to 9 December 2011.
- **License:** CC BY 4.0; attribution is retained here.

The raw workbook is downloaded locally by `src/data_download.py` and excluded from Git commits because it is approximately 22.6 MB.

## Technology stack

Python 3, Jupyter, Pandas, NumPy, Matplotlib, Seaborn, Requests, and OpenPyXL.

## Key features

- Reproducible download from the official UCI source.
- Inspection of rows, columns, data types, descriptive statistics, missingness, duplicates, products, customers, and countries.
- Transparent treatment of duplicate rows, cancellations, invalid quantities/prices, missing descriptions, and missing CustomerID values.
- Feature engineering for Revenue, Year, Month, Year-Month, Date, daily sales, and monthly sales.
- Sales, product, country, customer, correlation, and IQR outlier analysis.
- Nine saved visualizations with readable labels and professional formatting.

## Data cleaning methodology

1. Load the official XLSX workbook.
2. Strip and standardize text fields and parse `InvoiceDate`.
3. Remove exact duplicate rows.
4. Identify cancellations using `InvoiceNo` values beginning with `C` and separate them from positive sales.
5. Exclude non-positive quantities and unit prices from positive-sales analysis.
6. Retain missing CustomerID rows for overall sales and product analysis; exclude them only from customer-specific calculations.
7. Create `Revenue = Quantity × UnitPrice`.
8. Flag, but do not automatically delete, revenue outliers using the IQR method.
9. Print counts before and after major operations.

## Visualizations

1. Monthly revenue trend
2. Top 10 countries by revenue
3. Top 10 products by revenue
4. Revenue distribution histogram
5. Quantity distribution histogram
6. Quantity vs unit price scatter plot
7. Revenue distribution box plot
8. Numerical correlation heatmap
9. Country-wise sales contribution pie chart

![Monthly revenue trend](visualizations/charts/monthly_revenue_trend.png)

![Top countries by revenue](visualizations/charts/top_10_countries_by_revenue.png)

![Top products by revenue](visualizations/charts/top_10_products_by_revenue.png)

## Findings and recommendations

The notebook computes the highest-revenue country, top products, strongest sales month, customer metrics, and data-quality counts directly from the downloaded UCI data. No analytical results are hardcoded. Run the notebook to see the exact values for the current source file.

Recommendations are framed as hypotheses for this historical dataset: prioritize inventory and shipping capacity around high-contribution countries and products; use monthly patterns to inform promotions and staffing; use identified-customer activity as a starting point for retention and RFM analysis; and improve CustomerID completeness, cancellation monitoring, and validation checks.

Do not confuse revenue with profit: product cost, discounts, shipping, returns, and operating expenses are not fully represented.

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/Online-Retail-EDA-Analysis.git
cd Online-Retail-EDA-Analysis
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Execution

Download the official dataset:

```bash
python src/data_download.py
```

Run the analysis module after downloading:

```bash
PYTHONPATH=src python src/analysis.py
```

Launch Jupyter and open `notebooks/Online_Retail_EDA.ipynb`. To execute it non-interactively from the repository root:

```bash
jupyter nbconvert --to notebook --execute notebooks/Online_Retail_EDA.ipynb --output-dir /tmp/online-retail-executed
```

## Project structure

```text
Online-Retail-EDA-Analysis/
├── data/
│   ├── raw/                 # Downloaded UCI workbook; ignored by Git
│   └── processed/           # Optional derived files; ignored by Git
├── notebooks/
│   └── Online_Retail_EDA.ipynb
├── src/
│   ├── data_download.py
│   ├── data_cleaning.py
│   └── analysis.py
├── visualizations/charts/
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Limitations and future improvements

This is one historical retailer and one year of transaction data. Missing CustomerID values limit customer-level analysis; invoice lines are not profit measures; cancellations and returns require domain context; and IQR flags are investigation signals rather than errors. Future work could add RFM segmentation, customer cohort analysis, sales forecasting, advanced customer behavior analysis, an interactive Power BI dashboard, and profitability analysis with cost data.

## Author

**Pushkar** — Data Science / Data Analytics student and Yuva Intern assignment author.
