import pandas as pd

# Load Distance Analysis Dataset
file_path = "Analysis/Route_Analysis/distance_analysis_results.csv"
df = pd.read_csv(file_path)

print("Route Performance Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nAvailable Columns:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())
# Route-wise Order Analysis

route_analysis = df.groupby(
    ["Factory", "City", "State/Province", "Country/Region"]
).agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Distance_KM=("Distance (KM)", "mean")
).reset_index()

route_analysis = route_analysis.sort_values(
    by="Total_Orders",
    ascending=False
)

print("\nTop 10 Routes by Order Volume:")
print(route_analysis.head(10))
# Longest Routes Analysis

print("\nTop 10 Longest Routes:")
print(
    route_analysis.sort_values(
        by="Average_Distance_KM",
        ascending=False
    ).head(10)
)

# Shortest Routes Analysis

print("\nTop 10 Shortest Routes:")
print(
    route_analysis.sort_values(
        by="Average_Distance_KM",
        ascending=True
    ).head(10)
)
# Factory-wise Distance Analysis

factory_analysis = df.groupby("Factory").agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Distance_KM=("Distance (KM)", "mean"),
    Minimum_Distance_KM=("Distance (KM)", "min"),
    Maximum_Distance_KM=("Distance (KM)", "max")
).reset_index()

factory_analysis = factory_analysis.sort_values(
    by="Average_Distance_KM",
    ascending=False
)

print("\nFactory-wise Distance Comparison:")
print(factory_analysis)
# Ship Mode Performance Analysis

ship_mode_analysis = df.groupby("Ship Mode").agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Lead_Time_Days=("Shipping Lead Time", "mean"),
    Average_Distance_KM=("Distance (KM)", "mean"),
    Total_Sales=("Sales", "sum")
).reset_index()

ship_mode_analysis = ship_mode_analysis.sort_values(
    by="Average_Lead_Time_Days",
    ascending=True
)

print("\nShip Mode Performance Comparison:")
print(ship_mode_analysis)

print("\nFastest Shipping Mode:")
print(ship_mode_analysis.head(1))

print("\nSlowest Shipping Mode:")
print(ship_mode_analysis.tail(1))
# Shipping Efficiency Analysis

df["Shipping Status"] = df["Shipping Lead Time"].apply(
    lambda x: "Delayed" if x > 3
    else "Within Acceptable Limit" if x == 3
    else "On Time"
)

efficiency_analysis = df.groupby("Shipping Status").agg(
    Total_Shipments=("Order ID", "nunique")
).reset_index()

print("\nShipping Efficiency Analysis:")
print(efficiency_analysis)

# Delay Percentage

total_shipments = df["Order ID"].nunique()

delayed_shipments = df.loc[
    df["Shipping Lead Time"] > 3, "Order ID"
].nunique()

delay_percentage = (
    delayed_shipments / total_shipments
) * 100

print("\nTotal Shipments:", total_shipments)
print("Delayed Shipments:", delayed_shipments)
print("Delay Percentage:", round(delay_percentage, 2), "%")
# Region-wise Shipping Analysis

region_analysis = df.groupby("Region").agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Distance_KM=("Distance (KM)", "mean"),
    Average_Lead_Time_Days=("Shipping Lead Time", "mean"),
    Total_Sales=("Sales", "sum")
).reset_index()

region_analysis = region_analysis.sort_values(
    by="Total_Orders",
    ascending=False
)

print("\nRegion-wise Shipping Analysis:")
print(region_analysis)
# Save Region-wise Analysis

region_analysis.to_csv(
    "Analysis/Route_Analysis/region_shipping_analysis.csv",
    index=False
)

print("\nRegion-wise Analysis Saved Successfully!")
# Save Route Performance Results

route_analysis.to_csv(
    "Analysis/Route_Analysis/route_performance_results.csv",
    index=False
)

factory_analysis.to_csv(
    "Analysis/Route_Analysis/factory_distance_summary.csv",
    index=False
)

print("\nRoute Performance Results Saved Successfully!")
# Bottom 10 Routes by Order Volume

bottom_routes = route_analysis.sort_values(
    by="Total_Orders",
    ascending=True
).head(10)

print("\nBottom 10 Routes by Order Volume:")
print(bottom_routes)

# Save Bottom 10 Routes

bottom_routes.to_csv(
    "Analysis/Route_Analysis/bottom_10_routes_by_order_volume.csv",
    index=False
)

print("\nBottom 10 Routes Saved Successfully!")
# High-Volume and Long-Distance Routes

high_volume_long_routes = route_analysis[
    (route_analysis["Total_Orders"] >= 100) &
    (route_analysis["Average_Distance_KM"] >= 2000)
].sort_values(
    by="Total_Orders",
    ascending=False
)

print("\nHigh-Volume and Long-Distance Routes:")
print(high_volume_long_routes)

# Save Results

high_volume_long_routes.to_csv(
    "Analysis/Route_Analysis/high_volume_long_distance_routes.csv",
    index=False
)

print("\nHigh-Volume Long-Distance Routes Saved Successfully!")
# Route Distance Efficiency Score

max_distance = route_analysis["Average_Distance_KM"].max()
min_distance = route_analysis["Average_Distance_KM"].min()

route_analysis["Distance_Efficiency_Score"] = (
    (max_distance - route_analysis["Average_Distance_KM"]) /
    (max_distance - min_distance)
) * 100

print("\nTop 10 Routes by Distance Efficiency Score:")
print(
    route_analysis.sort_values(
        by="Distance_Efficiency_Score",
        ascending=False
    ).head(10)
)
# Save Route Efficiency Results

route_analysis.to_csv(
    "Analysis/Route_Analysis/route_efficiency_results.csv",
    index=False
)

print("\nRoute Efficiency Results Saved Successfully!")