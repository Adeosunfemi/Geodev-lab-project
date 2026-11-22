
import rasterio

raster_path = "data/raw/Ibadan_North_DEM.tif"

with rasterio.open(raster_path) as src:
    print("=== RASTER INSPECTION ===")
    print("File:", raster_path)
    print("CRS:", src.crs)
    print("Width (columns):", src.width)
    print("Height (rows):", src.height)
    print("Number of bands:", src.count)
    print("Resolution:", src.res)
    print("Bounds:", src.bounds)
    print("NoData value:", src.nodata)
    print("Data type:", src.dtypes)
    print("Transform:", src.transform)

    left, bottom, right, top = src.bounds

    calculated_width = src.width * src.res[0]
    actual_width = right - left

    calculated_height = src.height * src.res[1]
    actual_height = top - bottom

    print("\n=== EXTENT CHECK ===")
    print("Calculated width:", calculated_width)
    print("Actual width:", actual_width)
    print("Calculated height:", calculated_height)
    print("Actual height:", actual_height)

    print(
        "Width check:",
        round(calculated_width, 3) == round(actual_width, 3)
    )

    print(
        "Height check:",
        round(calculated_height, 3) == round(actual_height, 3)
    )
