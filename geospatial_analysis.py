import pandas as pd
import folium
from folium.plugins import HeatMap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("sales_location_data.csv")
print("First 5 rows:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())

# 2. Key numbers
df["Sales_Per_Store"] = df["Total_Sales"] / df["Existing_Stores"].replace(0, pd.NA)
df["Sales_Per_Person"] = (df["Total_Sales"] / df["Population"]).round(2)
print(f"\nCities analysed      : {len(df)}")
print(f"Total sales          : ${df['Total_Sales'].sum():,.0f}")
print(f"Existing stores      : {df['Existing_Stores'].sum()}")
print(f"Cities with no store : {(df['Existing_Stores'] == 0).sum()}")

# 3. Top cities by sales
top_sales = df.sort_values("Total_Sales", ascending=False).head(10)
print("\nTop 10 cities by sales:")
print(top_sales[["City", "State", "Total_Sales", "Existing_Stores"]].to_string(index=False))

# 4. High demand but low presence = cities with NO store, ranked by sales
gap = df[df["Existing_Stores"] == 0].sort_values("Total_Sales", ascending=False)
print("\nHigh demand, no store (opportunity cities):")
print(gap[["City", "State", "Total_Sales", "Population"]].to_string(index=False))

# 5. Recommended 3 new store locations
recommended = gap.head(3)
print("\n===== RECOMMENDED 3 NEW STORE LOCATIONS =====")
for i, r in enumerate(recommended.itertuples(), 1):
    print(f"{i}. {r.City}, {r.State} - sales ${r.Total_Sales:,.0f}, population {r.Population:,.0f}, 0 stores")

# 6. Map: sales heatmap + existing stores + recommended locations
m = folium.Map(location=[39.5, -98.35], zoom_start=4, tiles="OpenStreetMap")
HeatMap(df[["Latitude", "Longitude", "Total_Sales"]].values.tolist(), radius=30, blur=22,
        name="Sales heatmap").add_to(m)
stores_layer = folium.FeatureGroup(name="Existing stores (blue)")
for r in df[df["Existing_Stores"] > 0].itertuples():
    folium.CircleMarker([r.Latitude, r.Longitude], radius=5 + r.Existing_Stores, color="blue", fill=True,
        fill_opacity=0.7, tooltip=f"{r.City}: {r.Existing_Stores} store(s), sales ${r.Total_Sales:,.0f}").add_to(stores_layer)
stores_layer.add_to(m)
gap_layer = folium.FeatureGroup(name="No store yet (orange)")
for r in gap.itertuples():
    folium.CircleMarker([r.Latitude, r.Longitude], radius=7, color="orange", fill=True, fill_opacity=0.8,
        tooltip=f"{r.City}: NO store, sales ${r.Total_Sales:,.0f}").add_to(gap_layer)
gap_layer.add_to(m)
rec_layer = folium.FeatureGroup(name="Recommended new stores (red)")
for i, r in enumerate(recommended.itertuples(), 1):
    folium.Marker([r.Latitude, r.Longitude], icon=folium.Icon(color="red", icon="star"),
        tooltip=f"#{i} Recommended: {r.City}, {r.State} (sales ${r.Total_Sales:,.0f})").add_to(rec_layer)
rec_layer.add_to(m)
folium.LayerControl().add_to(m)
m.save("sales_map.html")

# 7. Charts (images)
top_sales.set_index("City")["Total_Sales"].div(1e6).plot.barh(color="#3d405b")
plt.gca().invert_yaxis(); plt.title("Top 10 Cities by Sales ($ million)"); plt.xlabel("Sales ($ million)")
plt.savefig("1_top_cities_sales.png", bbox_inches="tight"); plt.close()

colors = ["#e07a5f" if s == 0 else "#3d405b" for s in df.sort_values("Total_Sales", ascending=False).head(15)["Existing_Stores"]]
df.sort_values("Total_Sales", ascending=False).head(15).set_index("City")["Total_Sales"].div(1e6).plot.bar(color=colors)
plt.title("Top 15 Cities by Sales (orange = no store yet)"); plt.ylabel("Sales ($ million)"); plt.xticks(rotation=60, ha="right")
plt.savefig("2_sales_vs_presence.png", bbox_inches="tight"); plt.close()

plt.figure(figsize=(9, 5))
has = df[df["Existing_Stores"] > 0]
plt.scatter(has["Longitude"], has["Latitude"], s=has["Total_Sales"] / 1.5e5, c="#3d405b", alpha=0.6, label="Has store")
plt.scatter(gap["Longitude"], gap["Latitude"], s=gap["Total_Sales"] / 1.5e5, c="#e07a5f", alpha=0.8, label="No store")
for r in recommended.itertuples():
    plt.annotate(r.City, (r.Longitude, r.Latitude), fontweight="bold")
plt.title("Sales by Location (bubble size = sales)"); plt.xlabel("Longitude"); plt.ylabel("Latitude"); plt.legend()
plt.savefig("3_sales_map_static.png", bbox_inches="tight"); plt.close()

# 8. Save results
gap.to_csv("opportunity_cities.csv", index=False)
print("\nAnalysis completed. Open sales_map.html in your browser to see the interactive map.")
