
import pandas as pd


def print_counts(step, df):
    """Print the row count and distinct SKU count after a cleaning step."""
    print(
        f"{step}: Rows = {len(df)}, "
        f"Distinct SKUs = {df['sku_id'].nunique()}"
    )


def main():
    """Run the complete daily sales data-cleaning workflow."""
    # Read raw dataset
    df = pd.read_csv("data/raw_daily_sales.csv")

    print("A1 - DATA CLEANING")
    print_counts("Before cleaning", df)

    # Rule 1: Remove exact duplicate rows
    df = df.drop_duplicates().copy()
    print_counts("After Rule 1 - Remove duplicates", df)

    # Rule 2: Standardise SKU IDs
    df["sku_id"] = df["sku_id"].str.strip().str.upper()
    print_counts("After Rule 2 - Standardise SKU IDs", df)

    # Rule 3: Convert selling price into integer INR
    df["price_inr"] = pd.to_numeric(
        df["selling_price"]
        .astype(str)
        .str.replace(r"[^\d]", "", regex=True),
        errors="coerce"
    ).astype("Int64")

    print_counts("After Rule 3 - Clean selling price", df)

    # Rule 4: Treat units above 1000 as entry errors
    error_count = (df["units_sold"] > 1000).sum()
    df.loc[df["units_sold"] > 1000, "units_sold"] = pd.NA

    print("Entry errors blanked:", error_count)
    print("Total blank units_sold:", df["units_sold"].isna().sum())
    print_counts("After Rule 4 - Fix entry errors", df)

    # Rule 5: Keep all other missing units as blank
    # Do not replace missing values with zero.

    # Save cleaned dataset
    clean_df = df[
        ["sale_date", "sku_id", "units_sold", "price_inr"]
    ]

    clean_df.to_csv("data/clean_daily_sales.csv", index=False)

    print("\nClean dataset saved successfully!")
    print("Final rows:", len(clean_df))
    print("Final distinct SKUs:", clean_df["sku_id"].nunique())


if __name__ == "__main__":
    main()
