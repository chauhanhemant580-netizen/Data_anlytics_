import logging
from datetime import datetime
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from openpyxl.styles import Font, PatternFill, Alignment

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def load_data(file_path: str) -> pd.DataFrame:
    """Ingest raw CSV or Excel data into a DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    logger.info(f"Loading raw dataset from {path}")
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    elif path.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(path)
    raise ValueError(f"Unsupported file format: {path.suffix}")


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Standardize schema, deduplicate, clean text/numerics, and impute missing values."""
    metrics = {"initial_rows": len(df)}

    # 1. Standardize column names to snake_case
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^\w\s]", "", regex=True)
        .str.replace(r"\s+", "_", regex=True)
    )

    # 2. Remove exact duplicates and duplicate transaction IDs
    before_dedup = len(df)
    df = df.drop_duplicates()
    if "transaction_id" in df.columns:
        df = df.drop_duplicates(subset=["transaction_id"], keep="last")
    metrics["duplicates_removed"] = before_dedup - len(df)

    # 3. Clean text casing and whitespace
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        if col == "transaction_id":
            df[col] = df[col].astype(str).str.strip().str.upper()
        else:
            df[col] = df[col].astype(str).str.strip().str.title()
        df[col] = df[col].replace({"Nan": pd.NA, "None": pd.NA, "": pd.NA})

    # 4. Enforce data types (dates and currency numerics)
    if "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    if "revenue" in df.columns:
        df["revenue"] = (
            df["revenue"]
            .astype(str)
            .str.replace(r"[$,₹]", "", regex=True)
        )
        df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

    # 5. Drop rows missing critical identifiers or valid dates
    before_drop = len(df)
    critical_cols = [c for c in ["transaction_id", "order_date"] if c in df.columns]
    df = df.dropna(subset=critical_cols).copy()
    metrics["invalid_rows_dropped"] = before_drop - len(df)

    # 6. Impute missing non-critical fields
    if "revenue" in df.columns:
        metrics["revenue_imputed"] = int(df["revenue"].isna().sum())
        df["is_revenue_imputed"] = df["revenue"].isna()
        df["revenue"] = df["revenue"].fillna(df["revenue"].median())

    if "region" in df.columns:
        metrics["region_imputed"] = int(df["region"].isna().sum())
        df["region"] = df["region"].fillna("Unknown")

    if "customer_status" in df.columns:
        df["customer_status"] = df["customer_status"].fillna("Unknown")

    metrics["final_valid_rows"] = len(df)
    logger.info(f"Data cleaning summary: {metrics}")
    return df, metrics


def generate_report(df: pd.DataFrame, metrics: dict, output_dir: str = "output") -> None:
    """Generate formatted multi-sheet Excel report and visual summary charts."""
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # Aggregations
    region_summary = (
        df.groupby("region", as_index=False)
        .agg(
            total_orders=("transaction_id", "count"),
            total_revenue=("revenue", "sum"),
            avg_order_value=("revenue", "mean"),
        )
        .sort_values(by="total_revenue", ascending=False)
    )

    category_summary = (
        df.groupby("product_category", as_index=False)
        .agg(
            total_orders=("transaction_id", "count"),
            total_revenue=("revenue", "sum"),
        )
        .sort_values(by="total_revenue", ascending=False)
    )

    audit_df = pd.DataFrame(list(metrics.items()), columns=["Metric", "Value"])

    # Export formatted Excel report
    excel_file = out_path / "automated_sales_report.xlsx"
    with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
        region_summary.to_excel(writer, sheet_name="Regional_Summary", index=False)
        category_summary.to_excel(writer, sheet_name="Category_Summary", index=False)
        audit_df.to_excel(writer, sheet_name="Data_Quality_Log", index=False)
        df.to_excel(writer, sheet_name="Cleaned_Data", index=False)

        # Style headers across all sheets
        header_fill = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
        header_font = Font(color="FFFFFF", bold=True)
        for sheet_name in writer.sheets:
            ws = writer.sheets[sheet_name]
            for cell in ws[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")
            for col in ws.columns:
                max_len = max(len(str(cell.value or "")) for cell in col) + 4
                ws.column_dimensions[col[0].column_letter].width = max_len

    # Generate visual summary
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    axes[0].bar(region_summary["region"], region_summary["total_revenue"], color="#2563EB")
    axes[0].set_title("Total Revenue by Region")
    axes[0].set_xlabel("Region")
    axes[0].set_ylabel("Revenue")

    axes[1].bar(category_summary["product_category"], category_summary["total_revenue"], color="#0D9488")
    axes[1].set_title("Total Revenue by Category")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Revenue")
    axes[1].tick_params(axis="x", rotation=15)

    plt.tight_layout()
    chart_file = out_path / "visual_summary.png"
    plt.savefig(chart_file, dpi=150)
    plt.close()

    logger.info(f"Saved Excel report to {excel_file}")
    logger.info(f"Saved visual summary to {chart_file}")


if __name__ == "__main__":
    raw_df = load_data("data/raw/raw_sales.csv")
    cleaned_df, quality_metrics = clean_data(raw_df)
    generate_report(cleaned_df, quality_metrics)
