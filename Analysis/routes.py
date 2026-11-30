import pandas as pd

# Load cleaned dataset
file_path = "Data_Cleaning/cleaned_nassau_data.csv"

df = pd.read_csv(file_path,engine="python")

print("Route Analysis Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nProduct Names:")
print(df["Product Name"].unique())
# Map each product to its factory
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

# Create a new Factory column
df["Factory"] = df["Product Name"].map(factory_mapping)

# Check factory mapping
print("\nFactory Mapping Results:")
print(df[["Product Name", "Factory"]].drop_duplicates().to_string(index=False))

# Check if any product is not mapped
print("\nUnmapped Products:")
print(df[df["Factory"].isna()]["Product Name"].unique())
# Factory location coordinates
factory_locations = {
    "Lot's O' Nuts": (32.881893, -111.768036),
    "Wicked Choccy's": (32.076176, -81.088371),
    "Sugar Shack": (48.119140, -96.181150),
    "Secret Factory": (41.446333, -90.565487),
    "The Other Factory": (35.117500, -89.971107)
}

# Add factory latitude and longitude
df["Factory Latitude"] = df["Factory"].map(
    lambda x: factory_locations[x][0]
)

df["Factory Longitude"] = df["Factory"].map(
    lambda x: factory_locations[x][1]
)

print("\nFactory Coordinates:")
print(
    df[["Factory", "Factory Latitude", "Factory Longitude"]]
    .drop_duplicates()
    .to_string(index=False)
)
# Check customer locations
print("\nUnique States:")
print(df["State/Province"].nunique())

print("\nUnique Cities:")
print(df["City"].nunique())

print("\nSample Customer Locations:")
print(
    df[["City", "State/Province", "Country/Region"]]
    .drop_duplicates()
    .head(15)
    .to_string(index=False)
)
print("\nCountries in Dataset:")
print(df["Country/Region"].unique())

print("\nState/Province Names:")
print(sorted(df["State/Province"].dropna().unique()))

print("\nMissing Postal Codes:")
print(df["Postal Code"].isna().sum())
print("\nPostal Code Data Type:")
print(df["Postal Code"].dtype)

print("\nSample Postal Codes:")
print(df[["City", "State/Province", "Postal Code"]].head(10))