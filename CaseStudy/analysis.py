from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ipi_3d_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)
df["date"] = pd.to_datetime(df["date"])

print("=" * 50)
print("DATA ANALYSIS")
print("=" * 50)

print("\nCleaned dataset loaded successfully.")
print("Rows:", len(df))
print("Manufacturing groups:", df["group"].nunique())


# 1. Average production performance
abs_data = df[df["series"] == "abs"].copy()
avg_production = abs_data.groupby("group")["index"].mean().sort_values(ascending=False)

print("\n" + "=" * 50)
print("ANALYSIS 1 - AVERAGE PRODUCTION PERFORMANCE")
print("=" * 50)

print("\nTop 10 manufacturing groups:")
print(avg_production.head(10))

print("\nBottom 10 manufacturing groups:")
print(avg_production.tail(10))

print("\nHighest average production group:", avg_production.index[0])
print("Highest average production index:", round(avg_production.iloc[0], 3))

print("\nLowest average production group:", avg_production.index[-1])
print("Lowest average production index:", round(avg_production.iloc[-1], 3))


# 2. Year-on-year growth
yoy_data = df[df["series"] == "growth_yoy"].copy()
yoy_summary = yoy_data.groupby("group")["index"].agg(["mean", "median", "min", "max"])
yoy_summary = yoy_summary.sort_values("median", ascending=False)

print("\n" + "=" * 50)
print("ANALYSIS 2 - YEAR-ON-YEAR GROWTH")
print("=" * 50)

print("\nTop 10 groups by median YoY growth:")
print(yoy_summary.head(10))

print("\nBottom 10 groups by median YoY growth:")
print(yoy_summary.tail(10))

print("\nHighest median YoY growth group:", yoy_summary.index[0])
print("Median YoY growth:", round(yoy_summary.iloc[0]["median"], 3))

print("\nLowest median YoY growth group:", yoy_summary.index[-1])
print("Median YoY growth:", round(yoy_summary.iloc[-1]["median"], 3))


# 3. Production stability
production_volatility = abs_data.groupby("group")["index"].std().sort_values()

print("\n" + "=" * 50)
print("ANALYSIS 3 - PRODUCTION STABILITY")
print("=" * 50)

print("\n10 most stable manufacturing groups:")
print(production_volatility.head(10))

print("\n10 most volatile manufacturing groups:")
print(production_volatility.tail(10).sort_values(ascending=False))

print("\nMost stable group:", production_volatility.index[0])
print("Standard deviation:", round(production_volatility.iloc[0], 3))

print("\nMost volatile group:", production_volatility.index[-1])
print("Standard deviation:", round(production_volatility.iloc[-1], 3))


# Yearly production summary
yearly_production = abs_data.groupby(["year", "group"])["index"].mean().reset_index()

print("\n" + "=" * 50)
print("YEARLY PRODUCTION SUMMARY")
print("=" * 50)

print(yearly_production.head(15))


# Save analysis results
avg_production.rename("average_production_index").to_csv(OUTPUT_DIR / "average_production_by_group.csv")
yoy_summary.to_csv(OUTPUT_DIR / "yoy_growth_by_group.csv")
production_volatility.rename("production_volatility").to_csv(OUTPUT_DIR / "production_volatility_by_group.csv")
yearly_production.to_csv(OUTPUT_DIR / "yearly_production_by_group.csv", index=False)

print("\nAnalysis results saved successfully.")
print("Output folder:", OUTPUT_DIR)

print("\n" + "=" * 50)
print("ANALYSIS COMPLETED")
print("=" * 50)