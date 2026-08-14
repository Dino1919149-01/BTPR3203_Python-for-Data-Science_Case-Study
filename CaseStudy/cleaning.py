from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ipi_3d.csv"
OUTPUT_FILE = BASE_DIR / "data" / "ipi_3d_cleaned.csv"

# Load dataset
df = pd.read_csv(DATA_FILE)

print("=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)

print("\nDataset loaded successfully.")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\n--- Shape ---")
print(df.shape)

print("\n--- Columns ---")
print(df.columns.tolist())

print("\n--- First 5 Records ---")
print(df.head())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Descriptive Statistics ---")
print(df.describe(include="all"))

print("\n--- Series Distribution ---")
print(df["series"].value_counts())

print("\n--- Number of Industrial Groups ---")
print(df["group"].nunique())

print("\n--- Date Range ---")
print("Earliest date:", df["date"].min())
print("Latest date:", df["date"].max())


# Check data quality
print("\n" + "=" * 50)
print("DATA QUALITY CHECK")
print("=" * 50)

missing_values = df.isnull().sum()
duplicate_count = df.duplicated().sum()

print("\n--- Missing Values ---")
print(missing_values)
print("Total missing values:", missing_values.sum())

print("\n--- Duplicate Records ---")
print("Duplicates:", duplicate_count)

print("\n--- Unique Series ---")
print(df["series"].unique())

print("\n--- Overall Index Range ---")
print("Minimum:", df["index"].min())
print("Maximum:", df["index"].max())


# Remove duplicates
records_before = len(df)
df = df.drop_duplicates()
print("\nDuplicates removed:", records_before - len(df))


# Handle missing values
if df.isnull().sum().sum() > 0:
    df = df.dropna(subset=["series", "date", "group", "index"])
    print("Rows with missing required values were removed.")
else:
    print("No missing values required cleaning.")


# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")
invalid_dates = df["date"].isnull().sum()

if invalid_dates > 0:
    df = df.dropna(subset=["date"])

print("Invalid dates removed:", invalid_dates)


# Standardise industrial group codes
df["group"] = df["group"].astype(str).str.replace(".0", "", regex=False).str.zfill(3)


# Remove mining groups because this study focuses on manufacturing
records_before_filter = len(df)
df = df[~df["group"].isin(["061", "062"])].copy()

print("\n--- Manufacturing Filter ---")
print("Records before:", records_before_filter)
print("Records after :", len(df))
print("Records removed:", records_before_filter - len(df))


# Create time features for analysis
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["month_name"] = df["date"].dt.month_name()


# Validate each series separately
print("\n" + "=" * 50)
print("SERIES VALIDATION")
print("=" * 50)

abs_data = df[df["series"] == "abs"]
yoy_data = df[df["series"] == "growth_yoy"]
mom_data = df[df["series"] == "growth_mom"]

print("\n--- ABS ---")
print("Records:", len(abs_data))
print("Minimum:", abs_data["index"].min())
print("Maximum:", abs_data["index"].max())
print("Mean:", abs_data["index"].mean())

print("\n--- Growth YoY ---")
print("Records:", len(yoy_data))
print("Minimum:", yoy_data["index"].min())
print("Maximum:", yoy_data["index"].max())
print("Mean:", yoy_data["index"].mean())

print("\n--- Growth MoM ---")
print("Records:", len(mom_data))
print("Minimum:", mom_data["index"].min())
print("Maximum:", mom_data["index"].max())
print("Mean:", mom_data["index"].mean())


# Final validation
print("\n" + "=" * 50)
print("FINAL CLEANED DATASET")
print("=" * 50)

print("\nShape:", df.shape)

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\nDuplicates:", df.duplicated().sum())
print("Manufacturing groups:", df["group"].nunique())
print("Earliest date:", df["date"].min())
print("Latest date:", df["date"].max())

print("\n--- Series Distribution ---")
print(df["series"].value_counts())

print("\n--- Preview ---")
print(df.head(10))


# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned dataset saved successfully.")
print("File:", OUTPUT_FILE)
print("Final records:", len(df))
print("Final columns:", len(df.columns))