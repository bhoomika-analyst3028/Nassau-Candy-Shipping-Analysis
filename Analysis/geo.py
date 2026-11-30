import pandas as pd
import numpy as np
import pgeocode

# Load cleaned dataset
file_path = "Data_cleaning/cleaned_nassau_data.csv"

df = pd.read_csv(file_path)
# Create Factory Column

factory_mapping = {
    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Gum": "Secret Factory",
    "Kazookles": "The Other Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Fizzy Lifting Drinks": "Sugar Shack",
    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Hair Toffee": "The Other Factory",
    "Everlasting Gobstopper": "Secret Factory",
    "Fun Dip": "Sugar Shack"
}

df["Factory"] = df["Product Name"].map(factory_mapping)

print("Factory Mapping Completed!")
print("Unmapped Products:", df["Factory"].isna().sum())
print("\nFactory Mapping Verification:")
print(df[["Product Name", "Factory"]].drop_duplicates().to_string(index=False))

print("\nUnmapped Products:")
print(df["Factory"].isna().sum())

print("Geographical Analysis Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nAvailable Location Columns:")
print(df[["City", "State/Province", "Country/Region", "Postal Code"]].head())
# Extract unique customer locations
customer_locations = df[
    ["City", "State/Province", "Country/Region", "Postal Code"]
].drop_duplicates()

print("\nUnique Customer Locations:")
print(customer_locations.shape)

print("\nFirst 15 Unique Locations:")
print(customer_locations.head(15).to_string(index=False))
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

# Initialize geocoding service
geolocator = Nominatim(
    user_agent="nassau_candy_shipping_analysis"
)

geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1
)

# Create a small test using first 5 unique locations
test_locations = customer_locations.head(5).copy()

def get_coordinates(row):
    try:
        location = geocode({
            "city": row["City"],
            "state": row["State/Province"],
            "country": row["Country/Region"]
        })

        if location:
            return pd.Series({
                "Latitude": location.latitude,
                "Longitude": location.longitude
            })

    except Exception as e:
        print("Geocoding error:", e)

    return pd.Series({
        "Latitude": np.nan,
        "Longitude": np.nan
    })


# Test first 5 unique locations
test_locations = customer_locations.head(5).copy()

coordinates = test_locations.apply(
    get_coordinates, axis=1
).reset_index(drop=True)

test_locations = test_locations.reset_index(drop=True)

test_locations = pd.concat(
    [test_locations, coordinates], axis=1
)

print("\nCorrected Geocoding Test Results:")
print(test_locations.to_string(index=False))
print("\nCanada Postal Code Sample:")

canada_data = customer_locations[
    customer_locations["Country/Region"] == "Canada"
]

print(canada_data.head(10).to_string(index=False))
# Test postal code geocoding
us_geo = pgeocode.Nominatim("US")
ca_geo = pgeocode.Nominatim("CA")

print("\nUS Postal Code Test:")
print(us_geo.query_postal_code("77095"))

print("\nCanada Postal Code Test:")
print(ca_geo.query_postal_code("M7A"))
# Test geocoding for first 5 customer locations

# Load geocoding databases only once
us_geo = pgeocode.Nominatim("US")
ca_geo = pgeocode.Nominatim("CA")
def get_postal_coordinates(row):
    country = row["Country/Region"]
    postal_code = str(row["Postal Code"]).strip()

    if country == "United States":
        postal_code = postal_code.zfill(5)
        result = us_geo.query_postal_code(postal_code)

    elif country == "Canada":
        result = ca_geo.query_postal_code(postal_code)

    else:
        return pd.Series({
            "Latitude": np.nan,
            "Longitude": np.nan
        })

    return pd.Series({
        "Latitude": result.latitude,
        "Longitude": result.longitude
    })

        
test_data = customer_locations.head(5).copy()

test_coordinates = test_data.apply(
    get_postal_coordinates, axis=1
)

test_data = pd.concat(
    [test_data.reset_index(drop=True),
     test_coordinates.reset_index(drop=True)], axis=1
)

print("\nPostal Code Geocoding Results:")
print(test_data.to_string(index=False))
# Geocode all unique customer locations

all_coordinates = customer_locations.apply(
    get_postal_coordinates, axis=1
)

customer_locations_geo = pd.concat(
    [
        customer_locations.reset_index(drop=True),
        all_coordinates.reset_index(drop=True)
    ],
    axis=1
)

print("\nAll Customer Locations Geocoding Completed!")
print("Total Locations:", len(customer_locations_geo))

print("\nMissing Coordinates:")
print(customer_locations_geo[["Latitude", "Longitude"]].isna().sum())

customer_locations_geo.to_csv(
    "Analysis/Geographic_Analysis/customer_location_coordinates.csv",
    index=False
)

print("\nCustomer Coordinates File Saved Successfully!")
missing_locations = customer_locations_geo[
    customer_locations_geo["Latitude"].isna()
]

print("\nMissing Customer Locations:")
print(missing_locations.to_string(index=False))

print("\nMissing Locations by Country:")
print(missing_locations["Country/Region"].value_counts())
# Merge customer coordinates with main dataset

location_columns = [
    "City",
    "State/Province",
    "Country/Region",
    "Postal Code"
]

df["Postal Code"] = df["Postal Code"].astype(str).str.strip()

customer_locations_geo["Postal Code"] = (
    customer_locations_geo["Postal Code"].astype(str).str.strip()
)

df = df.merge(
    customer_locations_geo[
        location_columns + ["Latitude", "Longitude"]
    ],
    on=location_columns,
    how="left"
)

print("\nCustomer Coordinates Merged Successfully!")
print("Final Dataset Shape:", df.shape)

print("\nMissing Coordinates in Main Dataset:")
print(df[["Latitude", "Longitude"]].isna().sum())

print("\nFinal Dataset Saved Successfully!")
# Add Factory Coordinates

factory_locations = {
    "Lot's O' Nuts": (32.881893, -111.768036),
    "Wicked Choccy's": (32.076176, -81.088371),
    "Sugar Shack": (48.119140, -96.181150),
    "Secret Factory": (41.446333, -90.565487),
    "The Other Factory": (35.117500, -89.971107)
}

df["Factory Latitude"] = df["Factory"].map(
    lambda x: factory_locations[x][0]
)

df["Factory Longitude"] = df["Factory"].map(
    lambda x: factory_locations[x][1]
)

print("\nFactory Coordinates Added Successfully!")
print(df[["Factory", "Factory Latitude", "Factory Longitude"]].drop_duplicates().to_string(index=False))
df.to_csv(
    "Data_Cleaning/nassau_data_with_coordinates.csv",
    index=False
)
print("\nFinal Columns:")
print(df.columns.tolist())