import pandas as pd
import folium
import xyzservices.providers as xyz

# Load dataset
file_path = "Data_Cleaning/nassau_data_with_coordinates.csv"
df = pd.read_csv(file_path)

print("Geographic Map Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# Create map
geo_map = folium.Map(
    location=[39.8283, -98.5795],
    zoom_start=4,
    tiles=xyz.Esri.WorldGrayCanvas
)

# Add factory locations
factory_locations = df[
    ["Factory", "Factory Latitude", "Factory Longitude"]
].drop_duplicates()

for _, row in factory_locations.iterrows():
    folium.Marker(
        location=[
            row["Factory Latitude"],
            row["Factory Longitude"]
        ],
        popup=f"Factory: {row['Factory']}",
        tooltip=row["Factory"],
        icon=folium.Icon(color="red", icon="industry", prefix="fa")
    ).add_to(geo_map)

# Add unique customer locations
customer_locations = df[
    ["City", "State/Province", "Country/Region", "Latitude", "Longitude"]
].drop_duplicates()

for _, row in customer_locations.iterrows():
    folium.CircleMarker(
        location=[row["Latitude"], row["Longitude"]],
        radius=3,
        popup=f"{row['City']}, {row['State/Province']}, {row['Country/Region']}",
        color="blue",
        fill=True,
        fill_opacity=0.6
    ).add_to(geo_map)

# Save map
output_path = "Analysis/Visualizations/factory_customer_map.html"
geo_map.save(output_path)

print("\nInteractive Geographic Map Created Successfully!")
print("Map Saved At:", output_path)