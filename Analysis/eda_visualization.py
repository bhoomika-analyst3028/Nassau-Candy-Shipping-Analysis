import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("Data_Cleaning/cleaned_nassau_data.csv")

# Region-wise Sales
region_sales = df.groupby("Region")["Sales"].sum()

# Create Bar Chart
plt.figure(figsize=(8, 5))

region_sales.sort_values(ascending=False).plot(
    kind="bar",
    title="Region-wise Sales Analysis"
)

plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

# Save Chart
plt.savefig("Analysis/Visualizations/region_sales.png")

plt.show()
# Ship Mode-wise Orders Bar Chart

ship_mode_orders = df.groupby("Ship Mode")["Order ID"].nunique()

plt.figure(figsize=(8, 5))

ship_mode_orders.sort_values(ascending=False).plot(
    kind="bar",
    title="Ship Mode-wise Order Analysis"
)

plt.xlabel("Ship Mode")
plt.ylabel("Total Unique Orders")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("Analysis/Visualizations/ship_mode_orders.png")

plt.show()
# Shipping Lead Time Distribution

lead_time_counts = df["Shipping Lead Time"].value_counts().sort_index()

plt.figure(figsize=(7, 5))

plt.pie(
    lead_time_counts,
    labels=["Same Day (0 Days)", "1 Day", "2 Days"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Shipping Lead Time Distribution")
plt.tight_layout()

plt.savefig("Analysis/Visualizations/lead_time_distribution.png")

plt.show()
# Average Lead Time by Ship Mode

avg_lead_time = df.groupby("Ship Mode")["Shipping Lead Time"].mean()

plt.figure(figsize=(8, 5))

avg_lead_time.plot(
    kind="bar",
    title="Average Shipping Lead Time by Ship Mode"
)

plt.xlabel("Ship Mode")
plt.ylabel("Average Lead Time (Days)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("Analysis/Visualizations/avg_lead_time_by_ship_mode.png")
plt.show()
# Shipping Status Distribution

df["Shipping Status"] = df["Shipping Lead Time"].apply(
    lambda x: "Delayed" if x > 3
    else "Within Acceptable Limit" if x == 3
    else "On Time"
)

status_counts = df.groupby("Shipping Status")["Order ID"].nunique()

plt.figure(figsize=(7, 5))

status_counts.plot(
    kind="bar",
    title="Shipping Status Distribution"
)

plt.xlabel("Shipping Status")
plt.ylabel("Total Unique Orders")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Analysis/Visualizations/shipping_status_distribution.png")
plt.show()
# Average Distance by Ship Mode

distance_df = pd.read_csv(
    "Analysis/Route_Analysis/distance_analysis_results.csv"
)

avg_distance = distance_df.groupby("Ship Mode")["Distance (KM)"].mean()

plt.figure(figsize=(8, 5))

avg_distance.plot(
    kind="bar",
    title="Average Factory-to-Customer Distance by Ship Mode"
)

plt.xlabel("Ship Mode")
plt.ylabel("Average Distance (KM)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("Analysis/Visualizations/avg_distance_by_ship_mode.png")
plt.show()