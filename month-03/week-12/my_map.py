import geopandas as gpd
import rasterio
import matplotlib.pyplot as plt

slope_path = "data/processed/ibadan_north_slope.tif"
wards_path = "data/processed/wards.gpkg"
output_path = "month-03/week-12/my_map.png"

# Load Ibadan North ward boundaries
wards = gpd.read_file(wards_path)

# Open the clipped slope raster
with rasterio.open(slope_path) as src:
    slope = src.read(1, masked=True)
    bounds = src.bounds
    raster_crs = src.crs

# Match ward CRS to raster CRS
wards = wards.to_crs(raster_crs)

# Create figure
fig, ax = plt.subplots(figsize=(10, 9))

# Display slope raster
image = ax.imshow(
    slope,
    extent=[
        bounds.left,
        bounds.right,
        bounds.bottom,
        bounds.top
    ],
    cmap="YlOrRd",
    vmin=0,
    vmax=30
)

# Overlay ward boundaries
wards.boundary.plot(
    ax=ax,
    color="black",
    linewidth=0.5
)

# Colorbar
cbar = fig.colorbar(
    image,
    ax=ax,
    fraction=0.035,
    pad=0.03
)

cbar.set_label("Slope (degrees)")

# Title and axis labels
ax.set_title("Terrain Slope of Ibadan North", fontsize=14)
ax.set_xlabel("Easting (m)")
ax.set_ylabel("Northing (m)")

# Improve spacing
fig.tight_layout()

# Save map
plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

# Display map
plt.show()

print("Map saved to:", output_path)