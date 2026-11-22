
import geopandas as gpd
import rasterio
from rasterio.mask import mask
import numpy as np
import pandas as pd

# 1. Set file paths
slope_path = "data/processed/ibadan_north_slope.tif"
wards_path = "data/processed/wards.gpkg"
output_path = "data/processed/ward_mean_slope.csv"

# 2. Read the ward polygons
wards = gpd.read_file(wards_path)

# 3. Open the slope raster
with rasterio.open(slope_path) as src:
    # Make sure the ward layer uses the raster CRS
    wards = wards.to_crs(src.crs)

    results = []

    # 4. Loop through each ward
    for _, ward in wards.iterrows():
        geometry = [ward.geometry]

        # 5. Extract slope pixels within the ward
        clipped, transform = mask(
            src,
            geometry,
            crop=True,
            filled=False
        )

        # 6. Get valid slope values
        values = clipped[0].compressed()

        # 7. Calculate the mean slope
        mean_slope = np.mean(values) if values.size > 0 else np.nan

        # 8. Store the ward name and mean slope
        results.append({
            "ward_name": ward["ward_name"],
            "mean_slope_deg": round(float(mean_slope), 2)
            if not np.isnan(mean_slope) else np.nan
        })

# 9. Convert results to a DataFrame
df = pd.DataFrame(results)

# 10. Display results
print(df)

# 11. Save results to CSV
df.to_csv(output_path, index=False)

print("\nZonal statistics saved to:", output_path)
