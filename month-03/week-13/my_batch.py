"""
Batch processing of DEM tiles for Ibadan North LGA.

The script reprojects DEM tiles to EPSG:32631,
clips them to the Ibadan North boundary, and saves
the processed rasters in a separate output folder.

Run from the project root using:
    uv run python month-03/week-13/my_batch.py
"""
import numpy as np
from rasterio.io import MemoryFile
from pathlib import Path
from glob import glob
import logging
import time

import rasterio
import geopandas as gpd
from rasterio.mask import mask
from rasterio.warp import calculate_default_transform, reproject
from rasterio.enums import Resampling



# =========================
# SETTINGS
# =========================

INPUT_FOLDER = Path("My-Project/Data-/Raw Data")

BOUNDARY_FILE = (
    INPUT_FOLDER
    / "NGA_LGA_Boundaries_2_2609687066015738692"
    / "grid3_nga_boundary_vacclgas.shp"
)

OUTPUT_FOLDER = Path("data/processed/week13_dem_batch")

TARGET_CRS = "EPSG:32631"

OVERWRITE = False  # Set to False to skip existing outputs

LOG_FILE = Path("month-03/week-13/my_batch.log")

SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")

TEST_INPUT_FILE = Path("month-03/week-13/test_inputs/invalid_dem.txt")


def load_study_boundary():
    """
    Load the Ibadan North LGA boundary and reproject it
    to the target CRS when necessary.
    """

    boundary = gpd.read_file(BOUNDARY_FILE)

    # Select Ibadan North in Oyo State
    boundary = boundary[
        (boundary["lganame"] == "Ibadan North") &
        (boundary["statename"] == "Oyo")
    ]

    # Stop if the boundary is not found
    if boundary.empty:
        raise ValueError("Ibadan North boundary was not found.")

    # Reproject only when necessary
    if boundary.crs.to_string() != TARGET_CRS:
        boundary = boundary.to_crs(TARGET_CRS)

    print("Ibadan North boundary loaded successfully.")

    return boundary

def process_dem(raster_path, boundary):
    """
    Reproject one DEM tile to the target CRS,
    clip it to Ibadan North, and save the output.
    """

    output_name = raster_path.stem.replace(" (1)", "") + "_clipped.tif"
    output_path = OUTPUT_FOLDER / output_name

    # Skip existing output unless OVERWRITE is True
    if output_path.exists() and not OVERWRITE:
        logging.info(f"SKIPPED: {raster_path.name} - output already exists.")
        return "Skipped"

    with rasterio.open(raster_path) as src:

        if src.crs is None:
            raise ValueError(f"{raster_path.name} has no CRS.")

        # Calculate the new dimensions and transform
        transform, width, height = calculate_default_transform(
            src.crs,
            TARGET_CRS,
            src.width,
            src.height,
            *src.bounds
        )

        # Prepare the reprojected raster
        profile = src.profile.copy()
        profile.update(
            crs=TARGET_CRS,
            transform=transform,
            width=width,
            height=height,
            tiled=True,
            blockxsize=256,
            blockysize=256
)

        # Reproject in memory
        with MemoryFile() as memfile:
            with memfile.open(**profile) as warped:

                for band in range(1, src.count + 1):
                    reproject(
                        source=rasterio.band(src, band),
                        destination=rasterio.band(warped, band),
                        src_transform=src.transform,
                        src_crs=src.crs,
                        dst_transform=transform,
                        dst_crs=TARGET_CRS,
                        resampling=Resampling.bilinear,
                        src_nodata=src.nodata,
                        dst_nodata=src.nodata
                    )

                # Clip to Ibadan North
                geometries = [
                    geometry.__geo_interface__
                    for geometry in boundary.geometry
                ]

                clipped_data, clipped_transform = mask(
                    warped,
                    geometries,
                    crop=True,
                    nodata=src.nodata,
                    filled=False
                )

                # Stop if the clipped raster contains no valid pixels
                if np.ma.getmaskarray(clipped_data).all():
                    raise ValueError(
                        f"{raster_path.name} has no valid pixels inside Ibadan North."
                    )

                        # Prepare output metadata
                output_profile = warped.profile.copy()
                output_profile.update(
                    height=clipped_data.shape[1],
                    width=clipped_data.shape[2],
                    transform=clipped_transform,
                    nodata=src.nodata,
                    compress="lzw",
                    tiled=True,
                    blockxsize=256,
                    blockysize=256
                )

                # Save the clipped raster
                with rasterio.open(
                    output_path,
                    "w",
                    **output_profile
                ) as destination:
                    destination.write(clipped_data.filled(src.nodata))

        logging.info(f"SUCCESS: {raster_path.name} -> {output_path}")
        return "Success"

def run_batch():
    """Process all DEM tiles and record their results."""

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="w"
    )

    boundary = load_study_boundary()

    raster_files = sorted(
    [Path(file) for file in glob(str(INPUT_FOLDER / "*.tif"))]
    + [TEST_INPUT_FILE]
)

    results = []

    for raster_file in raster_files:
        raster_path = Path(raster_file)

        print(f"\nProcessing: {raster_path.name}")

        try:
            status = process_dem(raster_path, boundary)

            results.append({
                "filename": raster_path.name,
                "status": status,
                "message": "Processed successfully" if status == "Success"
                else "Output already exists"
            })

        except Exception as error:
            logging.error(f"FAILED: {raster_path.name} - {error}")

            results.append({
                "filename": raster_path.name,
                "status": "Failed",
                "message": str(error)
            })

            print(f"Failed: {error}")

    # Save the batch summary
    import pandas as pd

    summary = pd.DataFrame(results)
    summary.to_csv(SUMMARY_FILE, index=False)

    print("\nBatch processing completed.")
    print(summary)

if __name__ == "__main__":
    run_batch()