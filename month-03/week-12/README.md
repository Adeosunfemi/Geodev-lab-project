# Week 12: Terrain Slope Analysis of Ibadan North

## Project Question

How does terrain slope vary across the wards of Ibadan North?

## Data

- **Digital Elevation Model (DEM):** Ibadan North DEM downloaded from USGS.
- **Ward boundaries:** GRID3 NGA Operational Wards V3 0, from which the 12 wards of Ibadan North were extracted.

## Method

1. Inspected the DEM raster metadata, including CRS, dimensions, resolution, bounds, and NoData values.
2. Calculated terrain slope in degrees using NumPy and elevation differences with a central-difference approach.
3. Identified valid raster cells and clipped the slope raster to the Ibadan North ward boundary.
4. Calculated mean slope for each ward using zonal statistics.
5. Visualized the slope raster and overlaid the ward boundaries.

## Results

- **Minimum slope:** 0.00°
- **Maximum slope:** 26.91°
- **Mean slope:** 4.03°

### Ward Mean Slope

| Ward       | Mean Slope (°) |
| ---------- | -------------: |
| Agbowo     |           3.07 |
| Ago Tapa   |           7.61 |
| Agodi      |           4.98 |
| Bashorun   |           3.43 |
| Nalende    |           6.78 |
| Oke Are    |           8.03 |
| Oke Itunu  |           5.30 |
| Old Bodija |           3.80 |
| Sabo       |           3.14 |
| Samonda    |           3.76 |
| Sango      |           3.79 |
| Yemetu     |           5.63 |

## Key Finding

Oke Are recorded the highest mean slope at 8.03°, followed by Ago Tapa at 7.61°, while Agbowo had the lowest mean slope at 3.07°. The results show variation in terrain slope across the wards of Ibadan North.

## Limitation

The analysis used the available DEM tile. Areas not covered by the downloaded tile may lack elevation data. Additional DEM tiles were not joined because tile mosaicking is reserved for a later exercise.

## Outputs

- `my_inspect.py` — DEM inspection
- `my_index.py` — slope calculation and boundary clipping
- `my_zonal.py` — ward-level mean slope analysis
- `my_map.py` — slope map visualization
- `my_map.png` — exported map
- `data/processed/ward_mean_slope.csv` — zonal statistics
