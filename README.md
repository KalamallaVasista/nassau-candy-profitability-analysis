# Nassau Candy Distributor – Product Profitability Analysis

## Project Overview

This Data Analytics project analyzes the profitability of Nassau Candy Distributor's product portfolio.

The objective is to identify:

- Products generating the highest gross profit and gross margin
- High-sales products with weak margins
- Profitability differences across product divisions
- Products representing margin risk
- Revenue and profit concentration across the product portfolio
- Opportunities for pricing, cost optimization, and product rationalization

---

## Dataset

The dataset contains 10,194 transaction records and 18 original fields covering:

- Orders
- Customers
- Products
- Divisions
- Regions
- Sales
- Units
- Gross Profit
- Cost

The portfolio contains 15 products across three divisions:

- Chocolate
- Sugar
- Other

---

## Data Cleaning and Validation

The following checks were performed:

- Missing-value validation
- Duplicate-row validation
- Sales and cost validation
- Unit validation
- Gross profit validation
- Date parsing
- Product and division consistency checks

No records were removed during cleaning.

Additional analytical fields were created, including:

- Gross Margin (%)
- Profit per Unit
- Shipping Days
- Order Year
- Order Month
- Order Month Name
- Order Quarter

---

## Key Performance Indicators

The project analyzes:

- Gross Margin (%)
- Profit per Unit
- Revenue Contribution
- Profit Contribution
- Margin Volatility

---

## Key Findings

- Total Sales: **$141,783.63**
- Total Cost: **$48,340.83**
- Total Gross Profit: **$93,442.80**
- Overall Gross Margin: **65.91%**
- Total Units Sold: **38,654**

The Chocolate division generates approximately:

- **92.88% of total revenue**
- **95.06% of total gross profit**

Only **5 of 15 products** are required to generate at least 80% of total revenue and profit.

**Kazookles** represents the strongest margin-risk signal, with:

- Gross Margin: **7.69%**
- Cost Ratio: **92.31%**

---

## Analysis Performed

### Product Profitability Analysis

Products were evaluated using:

- Sales
- Gross Profit
- Gross Margin
- Profit per Unit
- Revenue Contribution
- Profit Contribution

Products were also segmented into:

- High Sales / High Margin
- High Sales / Low Margin
- Low Sales / High Margin
- Low Sales / Low Margin

### Division Performance Analysis

The Chocolate, Sugar, and Other divisions were compared using revenue, cost, gross profit, and gross margin.

### Profit Concentration Analysis

Pareto analysis was performed to determine the percentage of products responsible for at least 80% of:

- Revenue
- Gross Profit

### Cost and Margin Diagnostics

Cost ratios and gross margins were analyzed to identify cost-heavy and margin-poor products requiring pricing or cost review.

### Margin Volatility

Product margins were analyzed over time to identify profitability instability.

---

## Streamlit Dashboard

The interactive Streamlit dashboard contains:

### Product Profitability Overview

- Product margin leaderboard
- Profit contribution analysis

### Division Performance Dashboard

- Revenue vs gross profit
- Gross margin by division

### Cost vs Margin Diagnostics

- Cost vs sales analysis
- Margin-risk identification

### Profit Concentration Analysis

- Revenue Pareto analysis
- Profit Pareto analysis
- Product dependency indicators

### Dashboard Filters

Users can filter the analysis using:

- Date range
- Division
- Margin threshold
- Product search

---

## Run the Dashboard

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Streamlit

```powershell
streamlit run dashboard/app.py
```

---

## Project Structure

```text
Nassau Candy Profitability Analysis/
│
├── Data/
│   ├── Nassau Candy Distributor.csv
│   └── nassau_candy_cleaned.csv
│
├── dashboard/
│   └── app.py
│
├── images/
│   ├── cost_vs_sales_diagnostic.png
│   ├── division_margin_comparison.png
│   ├── division_revenue_vs_profit.png
│   ├── product_margin_leaderboard.png
│   ├── product_profit_contribution.png
│   ├── profit_pareto.png
│   └── revenue_pareto.png
│
├── reports/
│   ├── research_paper.md
│   └── executive_summary.md
│
├── src/
│   ├── data_inspection.py
│   ├── data_cleaning.py
│   ├── eda.py
│   └── visualizations.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Business Recommendations

- Protect the major Chocolate products that generate most revenue and profit.
- Review the pricing and cost structure of Kazookles.
- Review low-sales and low-margin products for repricing, cost reduction, or rationalization.
- Evaluate growth opportunities for high-margin products with low sales.
- Reduce long-term dependency on a small group of Chocolate products.

---

## Deliverables

- Data cleaning and validation
- Exploratory Data Analysis
- Profitability and cost analysis
- Product and division analysis
- Pareto analysis
- Streamlit dashboard
- Research paper
- Executive summary

---

## Tools Used

- Python
- Pandas
- Matplotlib
- Streamlit
- Git
- GitHub

---

## Author

**Kalamalla Vasista Kumar Reddy**

Data Analytics Internship Project  
Unified Mentor Private Limited