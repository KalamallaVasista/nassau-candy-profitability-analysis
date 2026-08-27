import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "nassau_candy_cleaned.csv"
IMAGE_DIR = BASE_DIR / "images"

IMAGE_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. Load cleaned data
# --------------------------------------------------

df = pd.read_csv(DATA_PATH)


# --------------------------------------------------
# 3. Product-level aggregation
# --------------------------------------------------

product_analysis = (
    df.groupby(
        ["Product Name", "Division"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum"),
        Units=("Units", "sum")
    )
)


product_analysis["Gross Margin (%)"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Sales"]
) * 100


product_analysis["Profit Contribution (%)"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Gross_Profit"].sum()
) * 100


# --------------------------------------------------
# 4. Product Gross Margin Leaderboard
# --------------------------------------------------

margin_chart = product_analysis.sort_values(
    "Gross Margin (%)",
    ascending=True
)

plt.figure(figsize=(10, 7))

plt.barh(
    margin_chart["Product Name"],
    margin_chart["Gross Margin (%)"]
)

plt.xlabel("Gross Margin (%)")
plt.ylabel("Product")
plt.title("Product Gross Margin Leaderboard")

plt.tight_layout()

plt.savefig(
    IMAGE_DIR / "product_margin_leaderboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 5. Product Profit Contribution
# --------------------------------------------------

profit_chart = product_analysis.sort_values(
    "Profit Contribution (%)",
    ascending=True
)

plt.figure(figsize=(10, 7))

plt.barh(
    profit_chart["Product Name"],
    profit_chart["Profit Contribution (%)"]
)

plt.xlabel("Profit Contribution (%)")
plt.ylabel("Product")
plt.title("Product Profit Contribution")

plt.tight_layout()

plt.savefig(
    IMAGE_DIR / "product_profit_contribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Product profitability visualizations created successfully.")


# --------------------------------------------------
# 6. Division-level aggregation
# --------------------------------------------------

division_analysis = (
    df.groupby(
        "Division",
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Cost=("Cost", "sum")
    )
)


division_analysis["Gross Margin (%)"] = (
    division_analysis["Gross_Profit"]
    / division_analysis["Sales"]
) * 100


# --------------------------------------------------
# 7. Division Revenue vs Gross Profit
# --------------------------------------------------

x = range(len(division_analysis))

plt.figure(figsize=(8, 5))

plt.bar(
    [i - 0.2 for i in x],
    division_analysis["Sales"],
    width=0.4,
    label="Revenue"
)

plt.bar(
    [i + 0.2 for i in x],
    division_analysis["Gross_Profit"],
    width=0.4,
    label="Gross Profit"
)

plt.xticks(
    list(x),
    division_analysis["Division"]
)

plt.ylabel("Amount ($)")
plt.title("Division Revenue vs Gross Profit")
plt.legend()

plt.tight_layout()

plt.savefig(
    IMAGE_DIR / "division_revenue_vs_profit.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 8. Gross Margin by Division
# --------------------------------------------------

margin_division = division_analysis.sort_values(
    "Gross Margin (%)",
    ascending=True
)

plt.figure(figsize=(8, 5))

plt.barh(
    margin_division["Division"],
    margin_division["Gross Margin (%)"]
)

plt.xlabel("Gross Margin (%)")
plt.ylabel("Division")
plt.title("Gross Margin by Division")

plt.tight_layout()

plt.savefig(
    IMAGE_DIR / "division_margin_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Division performance visualizations created successfully.")


# --------------------------------------------------
# 9. Cost vs Sales Diagnostic
# --------------------------------------------------

product_analysis["Cost Ratio (%)"] = (
    product_analysis["Cost"]
    / product_analysis["Sales"]
) * 100


plt.figure(figsize=(9, 6))

plt.scatter(
    product_analysis["Sales"],
    product_analysis["Cost"],
    s=80
)


for _, row in product_analysis.iterrows():

    plt.annotate(
        row["Product Name"],
        (
            row["Sales"],
            row["Cost"]
        ),
        fontsize=7,
        xytext=(4, 4),
        textcoords="offset points"
    )


plt.xlabel("Sales ($)")
plt.ylabel("Cost ($)")
plt.title("Product Cost vs Sales")

plt.tight_layout()

plt.savefig(
    IMAGE_DIR / "cost_vs_sales_diagnostic.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Cost vs sales diagnostic visualization created successfully.")

# --------------------------------------------------
# 10. Revenue Pareto Chart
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


fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.bar(
    revenue_pareto["Product Name"],
    revenue_pareto["Sales"]
)

ax1.set_ylabel("Sales ($)")
ax1.set_xlabel("Product")
ax1.tick_params(axis="x", rotation=75)


ax2 = ax1.twinx()

ax2.plot(
    revenue_pareto["Product Name"],
    revenue_pareto["Cumulative Revenue (%)"],
    marker="o"
)

ax2.axhline(
    80,
    linestyle="--"
)

ax2.set_ylabel("Cumulative Revenue (%)")
ax2.set_ylim(0, 110)

plt.title("Revenue Pareto Analysis")

fig.tight_layout()

plt.savefig(
    IMAGE_DIR / "revenue_pareto.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 11. Profit Pareto Chart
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


fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.bar(
    profit_pareto["Product Name"],
    profit_pareto["Gross_Profit"]
)

ax1.set_ylabel("Gross Profit ($)")
ax1.set_xlabel("Product")
ax1.tick_params(axis="x", rotation=75)


ax2 = ax1.twinx()

ax2.plot(
    profit_pareto["Product Name"],
    profit_pareto["Cumulative Profit (%)"],
    marker="o"
)

ax2.axhline(
    80,
    linestyle="--"
)

ax2.set_ylabel("Cumulative Profit (%)")
ax2.set_ylim(0, 110)

plt.title("Profit Pareto Analysis")

fig.tight_layout()

plt.savefig(
    IMAGE_DIR / "profit_pareto.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


print("Pareto visualizations created successfully.")