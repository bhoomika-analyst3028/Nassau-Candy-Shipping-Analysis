import pandas as pd
import numpy as np

# Load dataset
file_path = "Data_Cleaning/nassau_data_with_coordinates.csv"

df = pd.read_csv(file_path)

print("Distance Analysis Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nAvailable Coordinate Columns:")
print(df[[
    "Factory Latitude",
    "Factory Longitude",
    "Latitude",
    "Longitude"
]].head())
# Haversine Distance Calculation

def calculate_distance(row):

    lat1 = np.radians(row["Factory Latitude"])
    lon1 = np.radians(row["Factory Longitude"])

    lat2 = np.radians(row["Latitude"])
    lon2 = np.radians(row["Longitude"])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1) * np.cos(lat2)
        * np.sin(dlon / 2) ** 2
    )

    c = 2 * np.arcsin(np.sqrt(a))

    distance = 6371 * c

    return distance


df["Distance (KM)"] = df.apply(calculate_distance, axis=1)

print("\nDistance Calculation Completed!")

print("\nFactory-to-Customer Distance:")
print(
    df[["Factory", "City", "Distance (KM)"]].head(10)
)

print("\nDistance Summary:")
print(df["Distance (KM)"].describe())
# Distance Category Analysis

def categorize_distance(distance):

    if distance < 500:
        return "Short Distance"

    elif distance < 1500:
        return "Medium Distance"

    elif distance < 3000:
        return "Long Distance"

    else:
        return "Very Long Distance"


df["Distance Category"] = df["Distance (KM)"].apply(
    categorize_distance
)

print("\nDistance Category Distribution:")
print(df["Distance Category"].value_counts())

print("\nDistance Category Summary:")
print(
    df.groupby("Distance Category")["Distance (KM)"]
    .agg(["count", "mean", "min", "max"])
)
# Save Distance Analysis Dataset

output_path = "Analysis/Route_Analysis/distance_analysis_results.csv"

df.to_csv(output_path, index=False)

print("\nDistance Analysis Dataset Saved Successfully!")
print("File:", output_path)