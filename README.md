# VirtualWorks Task 4 - Geospatial Data Analysis

Data Analytics internship task: analyze location-based sales data, visualize it geographically and find regions with high demand but low presence to recommend new store locations.

> **Note:** No dataset was provided with the task, so a sample dataset of 40 US cities was created (`sales_location_data.csv`). Populations are approximate and sales and store counts are sample values. The method and code work the same way on a real dataset.

## Files
- `geospatial_analysis.py` - Python script (Pandas, Folium, Matplotlib)
- `sales_location_data.csv` - city, state, latitude, longitude, population, total sales, existing stores
- `opportunity_cities.csv` - cities with high sales but no store (created by the script)
- `sales_map.html` - **interactive map** (download it and open in a browser; needs internet for map tiles)
- `output.txt` - printed results of the script
- `1_top_cities_sales.png`, `2_sales_vs_presence.png`, `3_sales_map_static.png` - charts

## What the analysis does
1. Loads and checks the data (no missing values)
2. Finds the top cities by sales
3. Finds high-demand cities with no store (demand gap)
4. Recommends the 3 cities with the highest sales and no store
5. Builds an interactive map: sales heatmap, existing stores (blue), cities without a store (orange), recommended locations (red stars). Layers can be switched on and off.

## Key findings
- 40 cities, total sales about $3.25 billion, 69 existing stores
- 8 cities have no store at all
- **Recommended new store locations:**
  1. **Phoenix, AZ** - sales $232.8M, no store
  2. **Austin, TX** - sales $116.4M, no store
  3. **Charlotte, NC** - sales $97.0M, no store
- Next best: Nashville, Oklahoma City, Raleigh

## How to run
```
pip install pandas folium matplotlib
python geospatial_analysis.py
```
Then open `sales_map.html` in a browser.
