"""Cleaning and feature engineering for the UCI Online Retail dataset."""
from pathlib import Path
from typing import Dict, Tuple
import pandas as pd

EXPECTED_COLUMNS = ["InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate", "UnitPrice", "CustomerID", "Country"]
PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_raw_data(path: Path) -> pd.DataFrame:
    """Load the UCI XLSX workbook and validate its schema."""
    data = pd.read_excel(path, engine="openpyxl")
    missing = set(EXPECTED_COLUMNS).difference(data.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {sorted(missing)}")
    return data[EXPECTED_COLUMNS].copy()


def clean_transactions(raw: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, Dict[str, int]]:
    """Clean transactions while retaining missing CustomerID rows for sales analysis."""
    data = raw.copy()
    report = {"rows_raw": len(data), "missing_values_raw": int(data.isna().sum().sum()), "duplicates_raw": int(data.duplicated().sum())}
    data["Description"] = data["Description"].fillna("Unknown").astype(str).str.strip().str.replace(r"\\s+", " ", regex=True)
    data["Country"] = data["Country"].astype(str).str.strip()
    data["InvoiceNo"] = data["InvoiceNo"].astype(str).str.strip()
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["UnitPrice"] = pd.to_numeric(data["UnitPrice"], errors="coerce")
    data["CustomerID"] = pd.to_numeric(data["CustomerID"], errors="coerce")
    data = data.drop_duplicates().copy()
    report["after_duplicates"] = len(data)
    report["duplicate_rows_removed"] = report["rows_raw"] - report["after_duplicates"]
    cancellations = data[data["InvoiceNo"].str.upper().str.startswith("C")].copy()
    sales = data[~data["InvoiceNo"].str.upper().str.startswith("C")].copy()
    report["cancellations"] = len(cancellations)
    report["positive_sales_before_validation"] = len(sales)
    sales = sales[sales["Quantity"] > 0].copy()
    report["non_positive_quantity_removed"] = report["positive_sales_before_validation"] - len(sales)
    sales = sales[sales["UnitPrice"] > 0].copy()
    report["non_positive_price_removed"] = report["positive_sales_before_validation"] - report["non_positive_quantity_removed"] - len(sales)
    sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]
    sales["Year"] = sales["InvoiceDate"].dt.year
    sales["Month"] = sales["InvoiceDate"].dt.month
    sales["YearMonth"] = sales["InvoiceDate"].dt.to_period("M").astype(str)
    sales["Date"] = sales["InvoiceDate"].dt.date
    sales["CustomerID"] = sales["CustomerID"].astype("Int64")
    report["positive_sales_final"] = len(sales)
    report["missing_customer_id_sales"] = int(sales["CustomerID"].isna().sum())
    report["missing_values_final"] = int(sales.isna().sum().sum())
    report["unique_products"] = int(sales["StockCode"].nunique())
    report["unique_countries"] = int(sales["Country"].nunique())
    return sales, cancellations, report


def iqr_outlier_flags(data: pd.DataFrame, column: str = "Revenue") -> pd.Series:
    """Flag IQR outliers without deleting them."""
    q1, q3 = data[column].quantile([0.25, 0.75])
    iqr = q3 - q1
    return (data[column] < q1 - 1.5 * iqr) | (data[column] > q3 + 1.5 * iqr)
