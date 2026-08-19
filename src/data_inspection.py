import pandas as pd

# Load the dataset
file_path = "Data/Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Display basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Financial validation
print("\n--- Financial Validation ---")

print("Zero Sales:", (df["Sales"] == 0).sum())
print("Negative Sales:", (df["Sales"] < 0).sum())

print("Zero Units:", (df["Units"] == 0).sum())
print("Negative Units:", (df["Units"] < 0).sum())

print("Zero Cost:", (df["Cost"] == 0).sum())
print("Negative Cost:", (df["Cost"] < 0).sum())

print("Negative Gross Profit:", (df["Gross Profit"] < 0).sum())


# Validate Gross Profit calculation
profit_difference = (
    df["Sales"] - df["Cost"] - df["Gross Profit"]
).abs()

print(
    "Rows with incorrect Gross Profit:",
    (profit_difference > 0.01).sum()
)


# Categorical validation
print("\n--- Categorical Summary ---")

print("Unique Divisions:", df["Division"].nunique())
print("Divisions:", df["Division"].unique())

print("Unique Regions:", df["Region"].nunique())
print("Regions:", df["Region"].unique())

print("Unique Ship Modes:", df["Ship Mode"].nunique())
print("Ship Modes:", df["Ship Mode"].unique())

print("Unique Products:", df["Product ID"].nunique())
print("Unique Customers:", df["Customer ID"].nunique())


# Date range inspection
print("\n--- Date Range Inspection ---")

print("Order Date Range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())

print("Ship Date Range:")
print(df["Ship Date"].min(), "to", df["Ship Date"].max())

# Date parsing investigation
print("\n--- Date Parsing Investigation ---")

order_dates = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

ship_dates = pd.to_datetime(
    df["Ship Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print("Invalid Order Dates:", order_dates.isna().sum())
print("Invalid Ship Dates:", ship_dates.isna().sum())

print("\nParsed Order Date Range:")
print(order_dates.min(), "to", order_dates.max())

print("\nParsed Ship Date Range:")
print(ship_dates.min(), "to", ship_dates.max())

print("\nFirst 5 Parsed Dates:")
print(
    pd.DataFrame({
        "Original Order Date": df["Order Date"].head(),
        "Parsed Order Date": order_dates.head(),
        "Original Ship Date": df["Ship Date"].head(),
        "Parsed Ship Date": ship_dates.head()
    })
)

# Calculate shipping duration
shipping_days = (ship_dates - order_dates).dt.days

print("\nShipping Duration Statistics:")
print(shipping_days.describe())

print("\nOrders with negative shipping duration:",
      (shipping_days < 0).sum())

print("\nOrders with shipping duration > 30 days:",
      (shipping_days > 30).sum())

# Product-Division consistency check
print("\n--- Product-Division Consistency ---")

product_division_counts = (
    df.groupby("Product Name")["Division"]
    .nunique()
    .sort_values(ascending=False)
)

print("Products associated with multiple divisions:")
print(product_division_counts[product_division_counts > 1])

print("\nProducts per division:")
print(
    df.groupby("Division")["Product Name"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nProduct-Division mapping:")
print(
    df[["Product Name", "Division"]]
    .drop_duplicates()
    .sort_values(["Division", "Product Name"])
    .to_string(index=False)
)

# --------------------------------------------------
# Cleaned Dataset Verification
# --------------------------------------------------

cleaned_file = "Data/nassau_candy_cleaned.csv"

cleaned_df = pd.read_csv(cleaned_file)

print("\n--- Cleaned Dataset Verification ---")

print("Cleaned Shape:")
print(cleaned_df.shape)

print("\nCleaned Columns:")
print(cleaned_df.columns.tolist())

print("\nNew Analytical Columns:")
print(
    cleaned_df[
        [
            "Gross Margin (%)",
            "Profit per Unit",
            "Shipping Days",
            "Order Year",
            "Order Month",
            "Order Month Name",
            "Order Quarter"
        ]
    ].head()
)

print("\nGross Margin Statistics:")
print(cleaned_df["Gross Margin (%)"].describe())

print("\nProfit per Unit Statistics:")
print(cleaned_df["Profit per Unit"].describe())