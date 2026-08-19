import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. File path
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "nassau_candy_cleaned.csv"


# --------------------------------------------------
# 2. Load cleaned dataset
# --------------------------------------------------

df = pd.read_csv(DATA_PATH)

print("Dataset shape:", df.shape)


# --------------------------------------------------
# 3. Overall business KPIs
# --------------------------------------------------

total_sales = df["Sales"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()

overall_margin = (
    total_profit / total_sales
) * 100


print("\n--- Overall Business KPIs ---")

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Cost: ${total_cost:,.2f}")
print(f"Total Gross Profit: ${total_profit:,.2f}")
print(f"Total Units Sold: {total_units:,}")
print(f"Overall Gross Margin: {overall_margin:.2f}%")


# --------------------------------------------------
# 4. Product-level profitability
# --------------------------------------------------

product_analysis = (
    df.groupby(
        ["Product ID", "Product Name", "Division"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Units=("Units", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum")
    )
)


# Product-level margin
product_analysis["Gross Margin (%)"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Sales"]
) * 100


# Profit per unit
product_analysis["Profit per Unit"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Units"]
)


# --------------------------------------------------
# 5. Product rankings
# --------------------------------------------------

print("\n--- Top Products by Gross Profit ---")

print(
    product_analysis
    .sort_values("Gross_Profit", ascending=False)
    [
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Gross Margin (%)"
        ]
    ]
    .head(10)
    .to_string(index=False)
)


print("\n--- Top Products by Gross Margin ---")

print(
    product_analysis
    .sort_values("Gross Margin (%)", ascending=False)
    [
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Gross Margin (%)"
        ]
    ]
    .head(10)
    .to_string(index=False)
)


print("\n--- Lowest Products by Gross Margin ---")

print(
    product_analysis
    .sort_values("Gross Margin (%)")
    [
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Gross Margin (%)"
        ]
    ]
    .head(10)
    .to_string(index=False)
)


# --------------------------------------------------
# 6. Division-level analysis
# --------------------------------------------------

division_analysis = (
    df.groupby("Division", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Units=("Units", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum")
    )
)

division_analysis["Gross Margin (%)"] = (
    division_analysis["Gross_Profit"]
    / division_analysis["Sales"]
) * 100


print("\n--- Division Performance ---")

print(
    division_analysis
    .sort_values("Gross_Profit", ascending=False)
    .to_string(index=False)
)

# --------------------------------------------------
# 7. Product Profitability Segmentation
# --------------------------------------------------

sales_median = product_analysis["Sales"].median()
margin_median = product_analysis["Gross Margin (%)"].median()

print("\n--- Segmentation Thresholds ---")
print(f"Median Product Sales: ${sales_median:,.2f}")
print(f"Median Product Margin: {margin_median:.2f}%")


def classify_product(row):
    high_sales = row["Sales"] >= sales_median
    high_margin = row["Gross Margin (%)"] >= margin_median

    if high_sales and high_margin:
        return "High Sales / High Margin"

    elif high_sales and not high_margin:
        return "High Sales / Low Margin"

    elif not high_sales and high_margin:
        return "Low Sales / High Margin"

    else:
        return "Low Sales / Low Margin"


product_analysis["Profitability Segment"] = (
    product_analysis.apply(
        classify_product,
        axis=1
    )
)


print("\n--- Product Profitability Segmentation ---")

print(
    product_analysis[
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Gross Margin (%)",
            "Profitability Segment"
        ]
    ]
    .sort_values(
        ["Profitability Segment", "Gross_Profit"],
        ascending=[True, False]
    )
    .to_string(index=False)
)


print("\n--- Segment Counts ---")

print(
    product_analysis[
        "Profitability Segment"
    ].value_counts()
)

# --------------------------------------------------
# 8. Revenue and Profit Contribution
# --------------------------------------------------

total_product_sales = product_analysis["Sales"].sum()
total_product_profit = product_analysis["Gross_Profit"].sum()

product_analysis["Revenue Contribution (%)"] = (
    product_analysis["Sales"] / total_product_sales
) * 100

product_analysis["Profit Contribution (%)"] = (
    product_analysis["Gross_Profit"] / total_product_profit
) * 100


print("\n--- Product Revenue and Profit Contribution ---")

print(
    product_analysis[
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Revenue Contribution (%)",
            "Profit Contribution (%)"
        ]
    ]
    .sort_values(
        "Profit Contribution (%)",
        ascending=False
    )
    .to_string(index=False)
)


print("\nContribution Validation:")

print(
    f"Total Revenue Contribution: "
    f"{product_analysis['Revenue Contribution (%)'].sum():.2f}%"
)

print(
    f"Total Profit Contribution: "
    f"{product_analysis['Profit Contribution (%)'].sum():.2f}%"
)

# --------------------------------------------------
# 9. Pareto Analysis - Revenue
# --------------------------------------------------

revenue_pareto = (
    product_analysis
    .sort_values("Sales", ascending=False)
    .copy()
)

revenue_pareto["Cumulative Revenue (%)"] = (
    revenue_pareto["Sales"].cumsum()
    / revenue_pareto["Sales"].sum()
) * 100


print("\n--- Revenue Pareto Analysis ---")

print(
    revenue_pareto[
        [
            "Product Name",
            "Sales",
            "Revenue Contribution (%)",
            "Cumulative Revenue (%)"
        ]
    ].to_string(index=False)
)


# Number of products required to reach at least 80%
revenue_80_count = (
    revenue_pareto["Cumulative Revenue (%)"] < 80
).sum() + 1

revenue_80_percentage = (
    revenue_80_count / len(revenue_pareto)
) * 100


print(
    f"\nProducts required to reach at least 80% of revenue: "
    f"{revenue_80_count} out of {len(revenue_pareto)}"
)

print(
    f"Percentage of products: "
    f"{revenue_80_percentage:.2f}%"
)


# --------------------------------------------------
# 10. Pareto Analysis - Profit
# --------------------------------------------------

profit_pareto = (
    product_analysis
    .sort_values("Gross_Profit", ascending=False)
    .copy()
)

profit_pareto["Cumulative Profit (%)"] = (
    profit_pareto["Gross_Profit"].cumsum()
    / profit_pareto["Gross_Profit"].sum()
) * 100


print("\n--- Profit Pareto Analysis ---")

print(
    profit_pareto[
        [
            "Product Name",
            "Gross_Profit",
            "Profit Contribution (%)",
            "Cumulative Profit (%)"
        ]
    ].to_string(index=False)
)


profit_80_count = (
    profit_pareto["Cumulative Profit (%)"] < 80
).sum() + 1

profit_80_percentage = (
    profit_80_count / len(profit_pareto)
) * 100


print(
    f"\nProducts required to reach at least 80% of profit: "
    f"{profit_80_count} out of {len(profit_pareto)}"
)

print(
    f"Percentage of products: "
    f"{profit_80_percentage:.2f}%"
)

# --------------------------------------------------
# 11. Cost Structure Diagnostics
# --------------------------------------------------

product_analysis["Cost Ratio (%)"] = (
    product_analysis["Cost"]
    / product_analysis["Sales"]
) * 100


print("\n--- Product Cost Structure ---")

print(
    product_analysis[
        [
            "Product Name",
            "Division",
            "Sales",
            "Cost",
            "Gross_Profit",
            "Cost Ratio (%)",
            "Gross Margin (%)",
            "Profit per Unit"
        ]
    ]
    .sort_values(
        "Cost Ratio (%)",
        ascending=False
    )
    .to_string(index=False)
)

# --------------------------------------------------
# 12. Margin Risk Classification
# --------------------------------------------------

def classify_margin_risk(row):

    margin = row["Gross Margin (%)"]

    if margin < 30:
        return "High Risk"

    elif margin < 50:
        return "Moderate Risk"

    else:
        return "Healthy"


product_analysis["Margin Risk"] = (
    product_analysis.apply(
        classify_margin_risk,
        axis=1
    )
)


print("\n--- Margin Risk Classification ---")

print(
    product_analysis[
        [
            "Product Name",
            "Division",
            "Sales",
            "Cost",
            "Gross_Profit",
            "Gross Margin (%)",
            "Cost Ratio (%)",
            "Margin Risk"
        ]
    ]
    .sort_values(
        "Gross Margin (%)"
    )
    .to_string(index=False)
)

# --------------------------------------------------
# 13. Business Action Flags
# --------------------------------------------------

def recommend_action(row):

    margin = row["Gross Margin (%)"]
    sales = row["Sales"]

    if margin < 30 and sales >= sales_median:
        return "Cost / Repricing Review"

    elif margin < 50 and sales < sales_median:
        return "Product Rationalization Review"

    elif margin >= margin_median and sales < sales_median:
        return "Growth Opportunity"

    else:
        return "Maintain / Monitor"


product_analysis["Recommended Action"] = (
    product_analysis.apply(
        recommend_action,
        axis=1
    )
)


print("\n--- Product Action Recommendations ---")

print(
    product_analysis[
        [
            "Product Name",
            "Division",
            "Sales",
            "Gross_Profit",
            "Gross Margin (%)",
            "Profitability Segment",
            "Margin Risk",
            "Recommended Action"
        ]
    ]
    .sort_values(
        "Gross Margin (%)"
    )
    .to_string(index=False)
)

# --------------------------------------------------
# 14. Margin Volatility Analysis
# --------------------------------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Year-Month"] = (
    df["Order Date"]
    .dt.to_period("M")
    .astype(str)
)

# Calculate monthly margin for each product
monthly_product_margin = (
    df.groupby(
        ["Product Name", "Year-Month"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum")
    )
)

monthly_product_margin["Monthly Margin (%)"] = (
    monthly_product_margin["Gross_Profit"]
    / monthly_product_margin["Sales"]
) * 100


# Calculate margin volatility
margin_volatility = (
    monthly_product_margin
    .groupby("Product Name")
    .agg(
        Margin_Volatility=("Monthly Margin (%)", "std"),
        Average_Monthly_Margin=("Monthly Margin (%)", "mean"),
        Months_Observed=("Year-Month", "nunique")
    )
    .reset_index()
)

# If a product appears in only one month,
# standard deviation cannot be calculated.
margin_volatility["Margin_Volatility"] = (
    margin_volatility["Margin_Volatility"].fillna(0)
)


print("\n--- Margin Volatility by Product ---")

print(
    margin_volatility
    .sort_values(
        "Margin_Volatility",
        ascending=False
    )
    .to_string(index=False)
)