import pandas as pd

file_path = "Dataset/Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")

print("Rows and Columns:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()
# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%d-%m-%Y"
)

print("\nOrder Date Range:")
print("Minimum:", df["Order Date"].min())
print("Maximum:", df["Order Date"].max())

print("\nShip Date Range:")
print("Minimum:", df["Ship Date"].min())
print("Maximum:", df["Ship Date"].max())

# Check orders shipped before order date
invalid_dates = df[df["Ship Date"] < df["Order Date"]]
print("\nShip Date before Order Date:", len(invalid_dates))
print("\nShip Mode Categories:")
print(df["Ship Mode"].value_counts())
# Create corrected shipping lead time based on Ship Mode

lead_time_mapping = {
    "Same Day": 0,
    "First Class": 1,
    "Second Class": 2,
    "Standard Class": 2
}

df["Shipping Lead Time"] = df["Ship Mode"].map(lead_time_mapping)

df["Corrected Ship Date"] = (
    df["Order Date"] +
    pd.to_timedelta(df["Shipping Lead Time"], unit="D")
)

print("\nCorrected Shipping Data:")
print(df[[
    "Order Date",
    "Ship Mode",
    "Shipping Lead Time",
    "Corrected Ship Date"
]].head(10))
print("\nLead Time Distribution:")
print(df["Shipping Lead Time"].value_counts().sort_index())

print("\nCorrected Lead Time Check:")
print(
    (df["Corrected Ship Date"] - df["Order Date"])
    .dt.days.value_counts().sort_index()
)

print("\nMaximum Lead Time:")
print(df["Shipping Lead Time"].max())
# Save cleaned dataset
output_path = "Data_Cleaning/cleaned_nassau_data.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", output_path)