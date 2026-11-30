import pandas as pd

# Load cleaned dataset
file_path = "Data_Cleaning/cleaned_nassau_data.csv"

df = pd.read_csv(file_path)

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Corrected Ship Date"] = pd.to_datetime(
    df["Corrected Ship Date"]
)

print("EDA Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())
# Calculate Business KPIs

total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()
total_orders = df["Order ID"].nunique()
average_lead_time = df["Shipping Lead Time"].mean()

print("\n========== BUSINESS KPIs ==========")

print("Total Sales:", round(total_sales, 2))
print("Total Gross Profit:", round(total_profit, 2))
print("Total Units Sold:", total_units)
print("Total Unique Orders:", total_orders)
print("Average Shipping Lead Time:", round(average_lead_time, 2), "days")
# Region-wise Sales Analysis

region_sales = df.groupby("Region")["Sales"].sum()

print("\n========== REGION-WISE SALES ==========")
print(region_sales.sort_values(ascending=False))
# Ship Mode-wise Analysis

ship_mode_analysis = df.groupby("Ship Mode").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Sales=("Sales", "sum"),
    Average_Lead_Time=("Shipping Lead Time", "mean")
)

print("\n========== SHIP MODE ANALYSIS ==========")
print(ship_mode_analysis.round(2))
# State-wise Shipping Analysis

state_analysis = df.groupby("State/Province").agg(
    Total_Orders=("Order ID", "nunique"),
    Average_Lead_Time=("Shipping Lead Time", "mean"),
    Total_Sales=("Sales", "sum")
)

state_analysis = state_analysis.sort_values(
    by="Average_Lead_Time",
    ascending=False
)

print("\n========== STATE-WISE SHIPPING ANALYSIS ==========")
print(state_analysis.head(10).round(2))