import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = BASE_DIR / "Data" / "Nassau Candy Distributor.csv"
PROCESSED_DATA_PATH = BASE_DIR / "Data" / "nassau_candy_cleaned.csv"


# --------------------------------------------------
# 2. Load raw data
# --------------------------------------------------

df = pd.read_csv(RAW_DATA_PATH)

print("Raw dataset shape:", df.shape)


# --------------------------------------------------
# 3. Clean column names
# --------------------------------------------------

df.columns = df.columns.str.strip()


# --------------------------------------------------
# 4. Standardize text columns
# --------------------------------------------------

text_columns = [
    "Order ID",
    "Ship Mode",
    "Country/Region",
    "City",
    "State/Province",
    "Division",
    "Region",
    "Product ID",
    "Product Name"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()


# --------------------------------------------------
# 5. Convert dates
# --------------------------------------------------

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%d-%m-%Y",
    errors="coerce"
)


# --------------------------------------------------
# 6. Validate required fields
# --------------------------------------------------

required_columns = [
    "Sales",
    "Units",
    "Gross Profit",
    "Cost"
]

before_validation = len(df)

df = df.dropna(
    subset=[
        "Order Date",
        "Ship Date",
        "Sales",
        "Units",
        "Gross Profit",
        "Cost"
    ]
)


# --------------------------------------------------
# 7. Remove invalid financial records
# --------------------------------------------------

df = df[
    (df["Sales"] > 0)
    & (df["Units"] > 0)
    & (df["Cost"] > 0)
]


# --------------------------------------------------
# 8. Validate Gross Profit
# --------------------------------------------------

profit_difference = (
    df["Sales"] - df["Cost"] - df["Gross Profit"]
).abs()

df = df[profit_difference <= 0.01]


# --------------------------------------------------
# 9. Remove duplicate rows
# --------------------------------------------------

df = df.drop_duplicates()


# --------------------------------------------------
# 10. Create analytical metrics
# --------------------------------------------------

df["Gross Margin (%)"] = (
    df["Gross Profit"] / df["Sales"]
) * 100

df["Profit per Unit"] = (
    df["Gross Profit"] / df["Units"]
)

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days


# --------------------------------------------------
# 11. Create useful date dimensions
# --------------------------------------------------

df["Order Year"] = df["Order Date"].dt.year

df["Order Month"] = df["Order Date"].dt.month

df["Order Month Name"] = (
    df["Order Date"].dt.strftime("%B")
)

df["Order Quarter"] = (
    "Q" + df["Order Date"].dt.quarter.astype(str)
)


# --------------------------------------------------
# 12. Final validation
# --------------------------------------------------

after_validation = len(df)

print("Cleaned dataset shape:", df.shape)

print(
    "Rows removed:",
    before_validation - after_validation
)

print(
    "Missing values after cleaning:",
    df.isnull().sum().sum()
)

print(
    "Duplicate rows after cleaning:",
    df.duplicated().sum()
)


# --------------------------------------------------
# 13. Save cleaned dataset
# --------------------------------------------------

df.to_csv(PROCESSED_DATA_PATH, index=False)

print(
    f"Cleaned dataset saved to: {PROCESSED_DATA_PATH}"
)