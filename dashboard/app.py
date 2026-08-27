import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path


# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    layout="wide"
)


# --------------------------------------------------
# 2. File Path
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "nassau_candy_cleaned.csv"


# --------------------------------------------------
# 3. Load Data
# --------------------------------------------------

@st.cache_data
def load_data():

    data = pd.read_csv(DATA_PATH)

    data["Order Date"] = pd.to_datetime(
        data["Order Date"]
    )

    return data


df = load_data()


# --------------------------------------------------
# 4. Dashboard Title
# --------------------------------------------------

st.title(
    "Nassau Candy Distributor - Profitability Dashboard"
)

st.caption(
    "Product profitability, division performance, "
    "cost diagnostics and profit concentration analysis"
)


# --------------------------------------------------
# 5. Sidebar Filters
# --------------------------------------------------

st.sidebar.header("Filters")


# Date Range Selector

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)


# Division Filter

division_options = sorted(
    df["Division"]
    .dropna()
    .unique()
)

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    options=division_options,
    default=division_options
)


# Margin Threshold Slider

margin_threshold = st.sidebar.slider(
    "Margin Threshold (%)",
    min_value=0,
    max_value=100,
    value=50,
    step=1
)


# Product Search

product_search = st.sidebar.text_input(
    "Search Product",
    placeholder="Enter product name"
)


# --------------------------------------------------
# 6. Apply Filters
# --------------------------------------------------

filtered_df = df.copy()


# Date Filter

if (
    isinstance(selected_dates, tuple)
    and len(selected_dates) == 2
):

    start_date = pd.to_datetime(
        selected_dates[0]
    )

    end_date = pd.to_datetime(
        selected_dates[1]
    )

    filtered_df = filtered_df[
        (filtered_df["Order Date"] >= start_date)
        &
        (filtered_df["Order Date"] <= end_date)
    ]


# Division Filter

if selected_divisions:

    filtered_df = filtered_df[
        filtered_df["Division"].isin(
            selected_divisions
        )
    ]

else:

    filtered_df = filtered_df.iloc[0:0]


# Product Search

if product_search:

    filtered_df = filtered_df[
        filtered_df["Product Name"]
        .str.contains(
            product_search,
            case=False,
            na=False
        )
    ]


# --------------------------------------------------
# 7. Empty Data Check
# --------------------------------------------------

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters."
    )

    st.stop()


# --------------------------------------------------
# 8. Overall KPI Calculations
# --------------------------------------------------

total_sales = filtered_df["Sales"].sum()

total_cost = filtered_df["Cost"].sum()

total_profit = filtered_df["Gross Profit"].sum()

total_units = filtered_df["Units"].sum()


if total_sales > 0:

    gross_margin = (
        total_profit
        / total_sales
    ) * 100

else:

    gross_margin = 0


# --------------------------------------------------
# 9. Overall Profitability KPI Cards
# --------------------------------------------------

st.subheader(
    "Overall Profitability"
)


col1, col2, col3, col4, col5 = st.columns(5)


col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)


col2.metric(
    "Total Cost",
    f"${total_cost:,.2f}"
)


col3.metric(
    "Gross Profit",
    f"${total_profit:,.2f}"
)


col4.metric(
    "Gross Margin",
    f"{gross_margin:.2f}%"
)


col5.metric(
    "Units Sold",
    f"{total_units:,.0f}"
)


# --------------------------------------------------
# 10. Product Profitability Overview
# --------------------------------------------------

st.subheader(
    "Product Profitability Overview"
)


product_analysis = (
    filtered_df.groupby(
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


# Product Margin Leaderboard

margin_chart = (
    product_analysis[
        [
            "Product Name",
            "Gross Margin (%)"
        ]
    ]
    .sort_values(
        "Gross Margin (%)",
        ascending=False
    )
    .set_index(
        "Product Name"
    )
)


# Profit Contribution

profit_contribution_chart = (
    product_analysis[
        [
            "Product Name",
            "Profit Contribution (%)"
        ]
    ]
    .sort_values(
        "Profit Contribution (%)",
        ascending=False
    )
    .set_index(
        "Product Name"
    )
)


col1, col2 = st.columns(2)


with col1:

    st.write(
        "Product Margin Leaderboard"
    )

    st.bar_chart(
        margin_chart
    )


with col2:

    st.write(
        "Profit Contribution by Product"
    )

    st.bar_chart(
        profit_contribution_chart
    )


# --------------------------------------------------
# 11. Division Performance Dashboard
# --------------------------------------------------

st.subheader(
    "Division Performance Dashboard"
)


division_analysis = (
    filtered_df.groupby(
        "Division",
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum")
    )
)


division_analysis["Gross Margin (%)"] = (
    division_analysis["Gross_Profit"]
    / division_analysis["Sales"]
) * 100


# Revenue vs Gross Profit

revenue_profit_chart = (
    division_analysis[
        [
            "Division",
            "Sales",
            "Gross_Profit"
        ]
    ]
    .rename(
        columns={
            "Sales": "Revenue",
            "Gross_Profit": "Gross Profit"
        }
    )
    .set_index(
        "Division"
    )
)


# Gross Margin Comparison

division_margin_chart = (
    division_analysis[
        [
            "Division",
            "Gross Margin (%)"
        ]
    ]
    .sort_values(
        "Gross Margin (%)",
        ascending=False
    )
    .set_index(
        "Division"
    )
)


col1, col2 = st.columns(2)


with col1:

    st.write(
        "Revenue vs Gross Profit"
    )

    st.bar_chart(
        revenue_profit_chart
    )


with col2:

    st.write(
        "Gross Margin by Division"
    )

    st.bar_chart(
        division_margin_chart
    )


# --------------------------------------------------
# Margin Distribution by Division
# --------------------------------------------------

st.write(
    "Margin Distribution by Division"
)


division_names = sorted(
    filtered_df["Division"]
    .dropna()
    .unique()
)


margin_data = [
    filtered_df.loc[
        filtered_df["Division"] == division,
        "Gross Margin (%)"
    ]

    for division in division_names
]


fig, ax = plt.subplots(
    figsize=(8, 5)
)


ax.boxplot(
    margin_data,
    tick_labels=division_names
)


ax.set_xlabel(
    "Division"
)

ax.set_ylabel(
    "Gross Margin (%)"
)

ax.set_title(
    "Gross Margin Distribution by Division"
)


plt.tight_layout()

st.pyplot(
    fig
)

plt.close(
    fig
)


# --------------------------------------------------
# 12. Cost vs Margin Diagnostics
# --------------------------------------------------

st.subheader(
    "Cost vs Margin Diagnostics"
)


cost_margin_analysis = (
    filtered_df.groupby(
        ["Product Name", "Division"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Cost=("Cost", "sum"),
        Gross_Profit=("Gross Profit", "sum")
    )
)


cost_margin_analysis["Gross Margin (%)"] = (
    cost_margin_analysis["Gross_Profit"]
    / cost_margin_analysis["Sales"]
) * 100


cost_margin_analysis["Cost Ratio (%)"] = (
    cost_margin_analysis["Cost"]
    / cost_margin_analysis["Sales"]
) * 100


# Margin Risk Flag

cost_margin_analysis["Margin Risk"] = (
    cost_margin_analysis["Gross Margin (%)"]
    < margin_threshold
)


# Cost vs Sales Scatter

st.write(
    "Cost vs Sales by Product"
)


st.scatter_chart(
    cost_margin_analysis,
    x="Sales",
    y="Cost"
)


# Margin Risk Products

st.write(
    f"Products Below {margin_threshold}% Margin"
)


risk_products = (
    cost_margin_analysis[
        cost_margin_analysis["Margin Risk"]
    ][
        [
            "Product Name",
            "Division",
            "Sales",
            "Cost",
            "Gross_Profit",
            "Gross Margin (%)",
            "Cost Ratio (%)"
        ]
    ]
    .sort_values(
        "Gross Margin (%)"
    )
)


if risk_products.empty:

    st.success(
        "No products fall below the selected margin threshold."
    )

else:

    st.dataframe(
        risk_products,
        use_container_width=True
    )


# --------------------------------------------------
# 13. Profit Concentration Analysis
# --------------------------------------------------

st.subheader(
    "Profit Concentration Analysis"
)


# Revenue Pareto Data

revenue_pareto = (
    product_analysis
    .sort_values(
        "Sales",
        ascending=False
    )
    .copy()
)


revenue_pareto["Cumulative Revenue (%)"] = (
    revenue_pareto["Sales"].cumsum()
    / revenue_pareto["Sales"].sum()
) * 100


# Profit Pareto Data

profit_pareto = (
    product_analysis
    .sort_values(
        "Gross_Profit",
        ascending=False
    )
    .copy()
)


profit_pareto["Cumulative Profit (%)"] = (
    profit_pareto["Gross_Profit"].cumsum()
    / profit_pareto["Gross_Profit"].sum()
) * 100


# --------------------------------------------------
# 80% Dependency Indicators
# --------------------------------------------------

revenue_80_count = (
    revenue_pareto[
        "Cumulative Revenue (%)"
    ]
    .lt(80)
    .sum()
    + 1
)


profit_80_count = (
    profit_pareto[
        "Cumulative Profit (%)"
    ]
    .lt(80)
    .sum()
    + 1
)


total_products = len(
    product_analysis
)


col1, col2 = st.columns(2)


col1.metric(
    "Products Generating 80% of Revenue",
    f"{revenue_80_count} of {total_products}"
)


col2.metric(
    "Products Generating 80% of Profit",
    f"{profit_80_count} of {total_products}"
)


# --------------------------------------------------
# Revenue Pareto Chart
# --------------------------------------------------

st.write(
    "Revenue Pareto Analysis"
)


fig, ax1 = plt.subplots(
    figsize=(10, 5)
)


ax1.bar(
    revenue_pareto["Product Name"],
    revenue_pareto["Sales"]
)


ax1.set_xlabel(
    "Product"
)

ax1.set_ylabel(
    "Sales ($)"
)

ax1.tick_params(
    axis="x",
    rotation=75
)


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


ax2.set_ylabel(
    "Cumulative Revenue (%)"
)

ax2.set_ylim(
    0,
    110
)


plt.title(
    "Revenue Pareto Analysis"
)

plt.tight_layout()


st.pyplot(
    fig
)

plt.close(
    fig
)


# --------------------------------------------------
# Profit Pareto Chart
# --------------------------------------------------

st.write(
    "Profit Pareto Analysis"
)


fig, ax1 = plt.subplots(
    figsize=(10, 5)
)


ax1.bar(
    profit_pareto["Product Name"],
    profit_pareto["Gross_Profit"]
)


ax1.set_xlabel(
    "Product"
)

ax1.set_ylabel(
    "Gross Profit ($)"
)

ax1.tick_params(
    axis="x",
    rotation=75
)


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


ax2.set_ylabel(
    "Cumulative Profit (%)"
)

ax2.set_ylim(
    0,
    110
)


plt.title(
    "Profit Pareto Analysis"
)

plt.tight_layout()


st.pyplot(
    fig
)

plt.close(
    fig
)