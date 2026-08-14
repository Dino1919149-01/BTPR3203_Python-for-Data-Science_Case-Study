from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ipi_3d_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)
df["date"] = pd.to_datetime(df["date"])
abs_data = df[df["series"] == "abs"].copy()

print("=" * 50)
print("DATA VISUALISATION")
print("=" * 50)


# Chart 1 - Top 10 average production groups
avg_production = abs_data.groupby("group")["index"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
avg_production.sort_values().plot(kind="barh")
plt.title("Top 10 Manufacturing Groups by Average Production Index")
plt.xlabel("Average Industrial Production Index")
plt.ylabel("Manufacturing Group")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart1_top_production.png", dpi=300)
plt.close()

print("\nChart 1 saved: chart1_top_production.png")


# Chart 2 - Top 10 most volatile groups
volatility = abs_data.groupby("group")["index"].std().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
volatility.sort_values().plot(kind="barh")
plt.title("Top 10 Most Volatile Manufacturing Groups")
plt.xlabel("Standard Deviation of Production Index")
plt.ylabel("Manufacturing Group")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart2_production_volatility.png", dpi=300)
plt.close()

print("Chart 2 saved: chart2_production_volatility.png")


# Chart 3 - Highest and lowest performing group trends
avg_all = abs_data.groupby("group")["index"].mean().sort_values(ascending=False)

highest_group = avg_all.index[0]
lowest_group = avg_all.index[-1]

selected_groups = [highest_group, lowest_group]
trend_data = abs_data[abs_data["group"].isin(selected_groups)]
yearly_trend = trend_data.groupby(["year", "group"])["index"].mean().reset_index()

plt.figure(figsize=(10, 6))

for group in selected_groups:
    group_data = yearly_trend[yearly_trend["group"] == group]
    plt.plot(group_data["year"], group_data["index"], marker="o", label=f"Group {group}")

plt.title("Production Trends of Highest and Lowest Performing Groups")
plt.xlabel("Year")
plt.ylabel("Average Industrial Production Index")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "chart3_production_trends.png", dpi=300)
plt.close()

print("Chart 3 saved: chart3_production_trends.png")

print("\nSelected groups for Chart 3:")
print("Highest performing group:", highest_group)
print("Lowest performing group:", lowest_group)

print("\nVisualisation completed successfully.")