import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
file_path = "Analysis/Route_Analysis/distance_analysis_results.csv"
df = pd.read_csv(file_path)

print("Geographic Visualization Dataset Loaded Successfully!")

# Factory-wise Average Distance
factory_distance = df.groupby("Factory")["Distance (KM)"].mean().sort_values(ascending=False)

# Create Bar Chart
plt.figure(figsize=(10, 6))

factory_distance.plot(kind="bar")

plt.title("Factory-wise Average Customer Distance")
plt.xlabel("Factory")
plt.ylabel("Average Distance (KM)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

# Save Chart
plt.savefig("Analysis/Visualizations/factory_average_distance.png")

plt.show()

print("\nFactory Distance Chart Saved Successfully!")
# Distance Category Distribution

distance_category = df["Distance Category"].value_counts()

plt.figure(figsize=(9, 6))

distance_category.plot(
    kind="bar",
    rot=0
)

plt.title("Customer Distance Category Distribution")
plt.xlabel("Distance Category")
plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig("Analysis/Visualizations/distance_category_distribution.png")

plt.show()

print("\nDistance Category Chart Saved Successfully!")
# Top 10 Longest Routes Chart

route_data = df.groupby(
    ["Factory", "City", "Country/Region"]
)["Distance (KM)"].mean().reset_index()

top_longest = route_data.sort_values(
    by="Distance (KM)",
    ascending=False
).head(10)

top_longest["Route"] = (
    top_longest["Factory"] + " → " +
    top_longest["City"] + ", " +
    top_longest["Country/Region"]
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_longest["Route"],
    top_longest["Distance (KM)"]
)

plt.title("Top 10 Longest Factory-to-Customer Routes")
plt.xlabel("Distance (KM)")
plt.ylabel("Route")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("Analysis/Visualizations/top_10_longest_routes.png")

plt.show()

print("\nTop 10 Longest Routes Chart Saved Successfully!")
# Top 10 Routes by Order Volume

route_orders = df.groupby(
    ["Factory", "City", "Country/Region"]
).agg(
    Total_Orders=("Order ID", "nunique")
).reset_index()

top_routes = route_orders.sort_values(
    by="Total_Orders",
    ascending=False
).head(10)

top_routes["Route"] = (
    top_routes["Factory"] + " → " +
    top_routes["City"] + ", " +
    top_routes["Country/Region"]
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_routes["Route"],
    top_routes["Total_Orders"]
)

plt.title("Top 10 Factory-to-Customer Routes by Order Volume")
plt.xlabel("Total Orders")
plt.ylabel("Route")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("Analysis/Visualizations/top_10_routes_by_order_volume.png")

plt.show()

print("\nTop 10 Routes by Order Volume Chart Saved Successfully!")
# Region-wise Average Distance Analysis

region_data = df.groupby("Region")["Distance (KM)"].mean().sort_values(
    ascending=False
)

plt.figure(figsize=(9, 6))

region_data.plot(
    kind="bar",
    title="Region-wise Average Factory-to-Customer Distance"
)

plt.xlabel("Region")
plt.ylabel("Average Distance (KM)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "Analysis/Visualizations/region_average_distance.png"
)

plt.show()

print("\nRegion-wise Average Distance Chart Saved Successfully!")
# Region-wise Order Volume Analysis

region_orders = df.groupby("Region")["Order ID"].nunique().sort_values(
    ascending=False
)

plt.figure(figsize=(9, 6))

region_orders.plot(
    kind="bar",
    title="Region-wise Total Order Analysis"
)

plt.xlabel("Region")
plt.ylabel("Total Unique Orders")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "Analysis/Visualizations/region_order_volume.png"
)

plt.show()

print("\nRegion-wise Order Volume Chart Saved Successfully!")
# State-wise Geographic Analysis

state_analysis = df.groupby(
    ["Country/Region", "State/Province"]
).agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Distance_KM=("Distance (KM)", "mean"),
    Average_Lead_Time_Days=("Shipping Lead Time", "mean"),
    Total_Sales=("Sales", "sum")
).reset_index()

# Top 10 States by Order Volume

print("\nTop 10 States by Order Volume:")
print(
    state_analysis.sort_values(
        by="Total_Orders",
        ascending=False
    ).head(10)
)

# Top 10 States by Average Distance

print("\nTop 10 States by Average Distance:")
print(
    state_analysis.sort_values(
        by="Average_Distance_KM",
        ascending=False
    ).head(10)
)

# Save Results

state_analysis.to_csv(
    "Analysis/Geographic_Analysis/state_geographic_analysis.csv",
    index=False
)

print("\nState Geographic Analysis Saved Successfully!")
# High-Volume and Long-Distance States

state_bottlenecks = state_analysis[
    (state_analysis["Total_Orders"] >= 100) &
    (state_analysis["Average_Distance_KM"] >= 2000)
].sort_values(
    by="Total_Orders",
    ascending=False
)

print("\nHigh-Volume and Long-Distance States:")
print(state_bottlenecks)

# Save Results

state_bottlenecks.to_csv(
    "Analysis/Geographic_Analysis/high_volume_long_distance_states.csv",
    index=False
)

print("\nGeographic Bottleneck Analysis Saved Successfully!")
# Geographic Bottleneck Visualization

bottleneck_distance = state_bottlenecks.set_index(
    "State/Province"
)["Average_Distance_KM"].sort_values(ascending=False)

plt.figure(figsize=(10, 6))

bottleneck_distance.plot(
    kind="bar",
    title="High-Volume Geographic Bottleneck States"
)

plt.xlabel("State")
plt.ylabel("Average Distance (KM)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig(
    "Analysis/Visualizations/geographic_bottleneck_states.png"
)

plt.show()

print("\nGeographic Bottleneck Chart Saved Successfully!")