"""Analysis tables, metrics, and visualizations for Online Retail EDA."""
from pathlib import Path
from typing import Dict
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from data_cleaning import iqr_outlier_flags

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CHART_DIR = PROJECT_ROOT / "visualizations" / "charts"


def summary_metrics(sales: pd.DataFrame) -> Dict[str, float]:
    """Calculate sales and customer metrics directly from cleaned transactions."""
    identified = sales.dropna(subset=["CustomerID"])
    return {
        "total_revenue": float(sales["Revenue"].sum()),
        "average_line_revenue": float(sales["Revenue"].mean()),
        "median_line_revenue": float(sales["Revenue"].median()),
        "revenue_std": float(sales["Revenue"].std()),
        "minimum_revenue": float(sales["Revenue"].min()),
        "maximum_revenue": float(sales["Revenue"].max()),
        "total_invoices": int(sales["InvoiceNo"].nunique()),
        "unique_customers": int(identified["CustomerID"].nunique()),
        "customer_revenue_rows": int(len(identified)),
    }


def generate_charts(sales: pd.DataFrame, output_dir: Path = CHART_DIR) -> None:
    """Generate the nine required charts."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")
    monthly = sales.groupby("YearMonth", as_index=False)["Revenue"].sum()
    country = sales.groupby("Country")["Revenue"].sum().nlargest(10).sort_values()
    products = sales.groupby("Description")["Revenue"].sum().nlargest(10).sort_values()

    fig, ax = plt.subplots(figsize=(12, 6)); sns.lineplot(data=monthly, x="YearMonth", y="Revenue", marker="o", color="#2563eb", ax=ax); ax.set(title="Monthly Revenue Trend", xlabel="Year-Month", ylabel="Revenue (GBP)"); ax.tick_params(axis="x", rotation=45); fig.tight_layout(); fig.savefig(output_dir / "monthly_revenue_trend.png", dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 6)); sns.barplot(x=country.values, y=country.index, hue=country.index, legend=False, palette="viridis", ax=ax); ax.set(title="Top 10 Countries by Revenue", xlabel="Revenue (GBP)", ylabel="Country"); fig.tight_layout(); fig.savefig(output_dir / "top_10_countries_by_revenue.png", dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(10, 7)); sns.barplot(x=products.values, y=products.index, hue=products.index, legend=False, palette="magma", ax=ax); ax.set(title="Top 10 Products by Revenue", xlabel="Revenue (GBP)", ylabel="Product"); fig.tight_layout(); fig.savefig(output_dir / "top_10_products_by_revenue.png", dpi=180); plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 6)); sns.histplot(sales["Revenue"], bins=50, kde=True, color="#059669", ax=ax); ax.set(title="Revenue Distribution", xlabel="Line Revenue (GBP)", ylabel="Frequency"); fig.tight_layout(); fig.savefig(output_dir / "revenue_distribution.png", dpi=180); plt.close(fig)
    quantity_sample = sales["Quantity"].clip(upper=sales["Quantity"].quantile(0.99)); fig, ax = plt.subplots(figsize=(9, 6)); sns.histplot(quantity_sample, bins=50, color="#7c3aed", ax=ax); ax.set(title="Quantity Distribution (Capped at 99th Percentile for Display)", xlabel="Quantity", ylabel="Frequency"); fig.tight_layout(); fig.savefig(output_dir / "quantity_distribution.png", dpi=180); plt.close(fig)
    plot_sample = sales.sample(n=min(15000, len(sales)), random_state=42); fig, ax = plt.subplots(figsize=(9, 6)); sns.scatterplot(data=plot_sample, x="Quantity", y="UnitPrice", alpha=0.35, s=20, color="#dc2626", ax=ax); ax.set(title="Quantity vs Unit Price", xlabel="Quantity", ylabel="Unit Price (GBP)"); fig.tight_layout(); fig.savefig(output_dir / "quantity_vs_unit_price.png", dpi=180); plt.close(fig)
    box_sample = sales.sample(n=min(20000, len(sales)), random_state=42); fig, ax = plt.subplots(figsize=(9, 6)); sns.boxplot(y=box_sample["Revenue"], color="#f59e0b", ax=ax); ax.set(title="Revenue Distribution – Box Plot", ylabel="Line Revenue (GBP)"); fig.tight_layout(); fig.savefig(output_dir / "revenue_box_plot.png", dpi=180); plt.close(fig)
    numeric = sales[["Quantity", "UnitPrice", "Revenue"]].corr(); fig, ax = plt.subplots(figsize=(7, 6)); sns.heatmap(numeric, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, square=True, ax=ax); ax.set(title="Numerical Correlation Heatmap"); fig.tight_layout(); fig.savefig(output_dir / "numerical_correlation_heatmap.png", dpi=180); plt.close(fig)
    country_all = sales.groupby("Country")["Revenue"].sum().sort_values(ascending=False); fig, ax = plt.subplots(figsize=(9, 9)); ax.pie(country_all.values, labels=country_all.index, autopct=lambda p: f"{p:.1f}%" if p >= 2 else "", startangle=90, textprops={"fontsize": 8}); ax.set_title("Country-wise Sales Contribution (Shares under 2% unlabeled)"); fig.tight_layout(); fig.savefig(output_dir / "country_sales_contribution_pie.png", dpi=180); plt.close(fig)


def top_tables(sales: pd.DataFrame) -> Dict[str, pd.DataFrame]:
    """Return reusable country, product, and monthly revenue tables."""
    return {
        "monthly_revenue": sales.groupby("YearMonth")["Revenue"].sum().sort_index().to_frame(),
        "country_revenue": sales.groupby("Country")["Revenue"].sum().sort_values(ascending=False).to_frame(),
        "product_revenue": sales.groupby("Description")["Revenue"].sum().sort_values(ascending=False).to_frame(),
        "product_quantity": sales.groupby("Description")["Quantity"].sum().sort_values(ascending=False).to_frame(),
    }
