import pandas as pd
import streamlit as st
from pathlib import Path


# --------------------------------------------------
# 1. Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    layout="wide"
)


# --------------------------------------------------
# 2. File path
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "nassau_candy_cleaned.csv"


# --------------------------------------------------
# 3. Load data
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
# 4. Dashboard title
# --------------------------------------------------

st.title("Nassau Candy Distributor - Profitability Dashboard")

st.caption(
    "Product profitability, division performance, "
    "cost diagnostics and profit concentration analysis"
)


# --------------------------------------------------
# 5. Sidebar filters
# --------------------------------------------------

st.sidebar.header("Filters")


# Date range selector
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)


# Division filter
division_options = sorted(
    df["Division"].dropna().unique()
)

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    options=division_options,
    default=division_options
)


# Margin threshold slider
margin_threshold = st.sidebar.slider(
    "Margin Threshold (%)",
    min_value=0,
    max_value=100,
    value=50,
    step=1
)


# Product search
product_search = st.sidebar.text_input(
    "Search Product",
    placeholder="Enter product name"
)


# --------------------------------------------------
# 6. Apply filters
# --------------------------------------------------

filtered_df = df.copy()


# Apply date filter
if isinstance(selected_dates, tuple) and len(selected_dates) == 2:

    start_date = pd.to_datetime(selected_dates[0])
    end_date = pd.to_datetime(selected_dates[1])

    filtered_df = filtered_df[
        (filtered_df["Order Date"] >= start_date)
        & (filtered_df["Order Date"] <= end_date)
    ]


# Apply division filter
if selected_divisions:

    filtered_df = filtered_df[
        filtered_df["Division"].isin(
            selected_divisions
        )
    ]


# Apply product search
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
# 7. Basic filtered KPI calculations
# --------------------------------------------------

total_sales = filtered_df["Sales"].sum()
total_cost = filtered_df["Cost"].sum()
total_profit = filtered_df["Gross Profit"].sum()
total_units = filtered_df["Units"].sum()


if total_sales > 0:

    gross_margin = (
        total_profit / total_sales
    ) * 100

else:

    gross_margin = 0


# --------------------------------------------------
# 8. KPI cards
# --------------------------------------------------

st.subheader("Overall Profitability")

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
# 9. Empty-data warning
# --------------------------------------------------

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters."
    )

    st.stop()
    
# --------------------------------------------------
# 10. Product Profitability Overview
# --------------------------------------------------

st.subheader("Product Profitability Overview")


product_analysis = (
    filtered_df.groupby(
        ["Product Name", "Division"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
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


# Margin leaderboard
margin_chart = (
    product_analysis[
        ["Product Name", "Gross Margin (%)"]
    ]
    .sort_values(
        "Gross Margin (%)",
        ascending=False
    )
    .set_index("Product Name")
)


# Profit contribution
profit_chart = (
    product_analysis[
        ["Product Name", "Profit Contribution (%)"]
    ]
    .sort_values(
        "Profit Contribution (%)",
        ascending=False
    )
    .set_index("Product Name")
)


col1, col2 = st.columns(2)


with col1:

    st.write("Product Margin Leaderboard")

    st.bar_chart(
        margin_chart
    )


with col2:

    st.write("Profit Contribution by Product")

    st.bar_chart(
        profit_chart
    )
    
# --------------------------------------------------
# 11. Division Performance Dashboard
# --------------------------------------------------

st.subheader("Division Performance Dashboard")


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


# --------------------------------------------------
# Revenue vs Gross Profit
# --------------------------------------------------

revenue_profit_chart = (
    division_analysis[
        ["Division", "Sales", "Gross_Profit"]
    ]
    .rename(
        columns={
            "Sales": "Revenue",
            "Gross_Profit": "Gross Profit"
        }
    )
    .set_index("Division")
)


# --------------------------------------------------
# Gross Margin by Division
# --------------------------------------------------

division_margin_chart = (
    division_analysis[
        ["Division", "Gross Margin (%)"]
    ]
    .sort_values(
        "Gross Margin (%)",
        ascending=False
    )
    .set_index("Division")
)


col1, col2 = st.columns(2)


with col1:

    st.write("Revenue vs Gross Profit")

    st.bar_chart(
        revenue_profit_chart
    )


with col2:

    st.write("Gross Margin by Division")

    st.bar_chart(
        division_margin_chart
    )

# --------------------------------------------------
# 12. Cost vs Margin Diagnostics
# --------------------------------------------------

st.subheader("Cost vs Margin Diagnostics")


# Product-level cost and margin analysis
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


# --------------------------------------------------
# Margin risk flag based on slider
# --------------------------------------------------

cost_margin_analysis["Margin Risk"] = (
    cost_margin_analysis["Gross Margin (%)"]
    < margin_threshold
)


# --------------------------------------------------
# Cost vs Sales scatter chart
# --------------------------------------------------

st.write("Cost vs Sales by Product")

st.scatter_chart(
    cost_margin_analysis,
    x="Sales",
    y="Cost"
)


# --------------------------------------------------
# Margin Risk Products
# --------------------------------------------------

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

st.subheader("Profit Concentration Analysis")


# --------------------------------------------------
# Revenue Pareto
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


# --------------------------------------------------
# Profit Pareto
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


# --------------------------------------------------
# 80% Dependency Indicators
# --------------------------------------------------

revenue_80_count = (
    revenue_pareto["Cumulative Revenue (%)"]
    .lt(80)
    .sum() + 1
)

profit_80_count = (
    profit_pareto["Cumulative Profit (%)"]
    .lt(80)
    .sum() + 1
)

total_products = len(product_analysis)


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
# Pareto Charts
# --------------------------------------------------

col1, col2 = st.columns(2)


with col1:

    st.write("Revenue Pareto Analysis")

    revenue_chart = (
        revenue_pareto[
            ["Product Name", "Cumulative Revenue (%)"]
        ]
        .set_index("Product Name")
    )

    st.line_chart(revenue_chart)


with col2:

    st.write("Profit Pareto Analysis")

    profit_chart = (
        profit_pareto[
            ["Product Name", "Cumulative Profit (%)"]
        ]
        .set_index("Product Name")
    )

    st.line_chart(profit_chart)