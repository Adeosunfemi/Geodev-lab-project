import os
import numpy as np
import geopandas as gpd
import rasterio
from rasterio.features import geometry_mask

dem_path = "data/raw/Ibadan_North_DEM.tif"
wards_path = "data/processed/wards.gpkg"
slope_path = "data/processed/ibadan_north_slope.tif"

# Load the ward boundaries
wards = gpd.read_file(wards_path)

with rasterio.open(dem_path) as src:
    dem = src.read(1).astype("float32")
    profile = src.profile.copy()
    nodata = src.nodata
    pixel_x, pixel_y = src.res
    transform = src.transform

    # Match ward CRS to the DEM
    wards = wards.to_crs(src.crs)

# Identify valid DEM cells
valid = dem != nodata

# Get neighboring elevation values
east = np.roll(dem, -1, axis=1)
west = np.roll(dem, 1, axis=1)
south = np.roll(dem, -1, axis=0)
north = np.roll(dem, 1, axis=0)

# Calculate elevation change
dz_dx = (east - west) / (2 * pixel_x)
dz_dy = (south - north) / (2 * pixel_y)

# Calculate slope in degrees
slope = np.degrees(
    np.arctan(np.sqrt(dz_dx**2 + dz_dy**2))
)

# Remove invalid cells and raster edges
valid_slope = (
    valid
    & np.roll(valid, -1, axis=1)
    & np.roll(valid, 1, axis=1)
    & np.roll(valid, -1, axis=0)
    & np.roll(valid, 1, axis=0)
)

valid_slope[0, :] = False
valid_slope[-1, :] = False
valid_slope[:, 0] = False
valid_slope[:, -1] = False

# Create the Ibadan North boundary mask
inside_boundary = geometry_mask(
    wards.geometry,
    out_shape=dem.shape,
    transform=transform,
    invert=True
)

# Keep only valid slope cells inside Ibadan North
valid_slope = valid_slope & inside_boundary
slope[~valid_slope] = np.nan

# Print slope statistics
print("=== SLOPE STATISTICS ===")
print("Minimum slope:", np.nanmin(slope))
print("Maximum slope:", np.nanmax(slope))
print("Mean slope:", np.nanmean(slope))

# Save the slope raster
os.makedirs("data/processed", exist_ok=True)

profile.update(
    dtype="float32",
    count=1,
    nodata=-9999.0
)

slope_output = np.where(
    valid_slope,
    slope,
    -9999.0
).astype("float32")

with rasterio.open(slope_path, "w", **profile) as dst:
    dst.write(slope_output, 1)

print("\nClipped slope raster saved to:", slope_path)