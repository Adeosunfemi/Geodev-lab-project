# Week 13 Independent Challenge: Batch Reprojection and Clipping of DEM Tiles for Ibadan North LGA

## 1. Project Overview

This project demonstrates the use of Python to automate the batch processing of Digital Elevation Model (DEM) raster tiles for Ibadan North Local Government Area (LGA), Oyo State, Nigeria.

The workflow uses Python libraries, including Rasterio and GeoPandas, to reproject multiple DEM tiles from WGS 84 (EPSG:4326) to WGS 84 / UTM Zone 31N (EPSG:32631), clip them to the Ibadan North LGA boundary, and save the resulting GeoTIFF files.

The process also incorporates error handling, logging, and CSV reporting to track successful and failed operations.

## 2. Research Question

How can Python be used to automate the reprojection and clipping of multiple DEM raster tiles to the Ibadan North LGA boundary while preserving the original datasets?

## 3. Project Objectives

The main objectives are to:

- Automate the processing of multiple DEM raster tiles.
- Reproject raster datasets from EPSG:4326 to EPSG:32631.
- Extract the Ibadan North LGA boundary from the GRID3 LGA boundary dataset.
- Clip DEM tiles to the Ibadan North study area.
- Save the processed rasters as GeoTIFF files.
- Implement error handling so that one failed input does not stop the entire batch.
- Generate a processing log and CSV summary.
- Preserve original raster datasets and existing processed outputs.

## 4. Data Sources and Input Data

The project uses the following datasets:

### DEM Raster Tiles

Two DEM tiles were used as input:

| Filename                   | Original CRS |
| -------------------------- | ------------ |
| `n07_e003_1arc_v3 (1).tif` | EPSG:4326    |
| `n07_e004_1arc_v3.tif`     | EPSG:4326    |

The DEM tiles have an approximate spatial resolution of 1 arc-second, equivalent to approximately 30 metres.

### Administrative Boundary

The study-area boundary was extracted from the GRID3 Nigeria LGA boundary dataset.

Source file:

`grid3_nga_boundary_vacclgas.shp`

The boundary dataset contains 774 LGA features. The Ibadan North LGA boundary was selected using the `lganame` and `statename` attributes:

- LGA Name: Ibadan North
- State: Oyo
- LGA Code: 31006

The original boundary dataset uses EPSG:4326.

## 5. Coordinate Reference System and Data Preparation

The source DEM tiles and administrative boundary were originally provided in EPSG:4326 (WGS 84).

For the analysis, the target coordinate reference system was selected as:

**EPSG:32631 – WGS 84 / UTM Zone 31N**

This projected coordinate system is suitable for spatial analysis and measurement in metres within the study area.

The processing workflow includes:

1. Loading the GRID3 administrative boundary.
2. Selecting Ibadan North LGA in Oyo State.
3. Reprojecting the selected boundary to EPSG:32631.
4. Reprojecting each DEM tile to EPSG:32631.
5. Clipping the reprojected DEM tiles using the Ibadan North boundary.

## 6. Methodology and Batch Processing Workflow

The processing was automated using a Python script named `my_batch.py`.

The script performs the following operations:

### Step 1: Load the Study Area Boundary

GeoPandas is used to load the GRID3 shapefile and extract Ibadan North LGA.

The selected boundary is reprojected to EPSG:32631 when necessary.

### Step 2: Identify Input Raster Files

The script searches the raw DEM folder for `.tif` files.

The files are sorted alphabetically before processing to ensure an organised and reproducible workflow.

### Step 3: Reproject DEM Tiles

Rasterio is used to reproject each DEM tile from EPSG:4326 to EPSG:32631.

Bilinear resampling is applied because elevation is continuous raster data.

### Step 4: Clip DEM Tiles

Each reprojected raster is clipped using the Ibadan North LGA boundary.

Only raster areas overlapping the study boundary are retained.

### Step 5: Save Processed Outputs

The resulting rasters are saved as GeoTIFF files in a dedicated output folder:

`data/processed/week13_dem_batch/`

### Step 6: Error Handling

A `try/except` block is implemented to handle processing errors.

If a raster fails, the error is recorded and the script continues processing the remaining inputs.

The script also checks for missing coordinate reference systems and invalid raster overlaps.

### Step 7: Logging and Reporting

Two reporting files are generated:

- `my_batch.log` – records processing activities, successful operations, and errors.
- `my_batch_summary.csv` – provides a summary of the processing status of each input file.

## 7. Python Libraries Used

| Library   | Purpose                                             |
| --------- | --------------------------------------------------- |
| Rasterio  | Raster reading, reprojection, clipping, and writing |
| GeoPandas | Loading and processing administrative boundaries    |
| NumPy     | Handling raster NoData masks                        |
| Pandas    | Generating the CSV processing summary               |
| Glob      | Finding input raster files                          |
| Pathlib   | Managing file and folder paths                      |
| Logging   | Recording processing activities and errors          |

## 8. Project Folder Structure

The relevant project files are organised as follows:

```text
Geodev-lab-project/
│
├── My-Project/
│   └── Data-/
│       └── Raw Data/
│           ├── n07_e003_1arc_v3 (1).tif
│           ├── n07_e004_1arc_v3.tif
│           └── NGA_LGA_Boundaries_2_2609687066015738692/
│               └── grid3_nga_boundary_vacclgas.shp
│
├── data/
│   └── processed/
│       └── week13_dem_batch/
│           └── n07_e003_1arc_v3_clipped.tif
│
└── month-03/
    └── week-13/
        │
        ├── test_inputs/
        │   └── invalid_dem.txt
        │
        ├── batch_convert.py
        ├── batch_run.log
        ├── batch_summary.csv
        ├── my_batch.py
        ├── my_batch.log
        ├── my_batch_summary.csv
        ├── paths_demo.py
        └── README.md
```

## 9. How to Run the Script

Run the following command from the project root directory:

```powershell
uv run python month-03/week-13/my_batch.py
```

The script automatically:

1. Loads the Ibadan North boundary.
2. Identifies the DEM raster files.
3. Reprojects and clips the input rasters.
4. Records successful and failed operations.
5. Generates the log and CSV summary.

## 10. Processing Results

Three inputs were processed during the batch test, including one deliberately invalid test file.

| Input File                 | Status  | Explanation                                             |
| -------------------------- | ------- | ------------------------------------------------------- |
| `invalid_dem.tif`          | Failed  | Deliberately invalid raster used to test error handling |
| `n07_e003_1arc_v3 (1).tif` | Success | Successfully reprojected and clipped to Ibadan North    |
| `n07_e004_1arc_v3.tif`     | Failed  | The raster does not overlap the Ibadan North boundary   |

### Successful Output

The following raster was successfully generated:

`n07_e003_1arc_v3_clipped.tif`

Output location:

`data/processed/week13_dem_batch/`

### Output Raster Properties

| Property                    | Value                      |
| --------------------------- | -------------------------- |
| Coordinate Reference System | EPSG:32631                 |
| Resolution                  | Approximately 30.68 metres |
| Width                       | 271 pixels                 |
| Height                      | 308 pixels                 |
| NoData Value                | -32767                     |
| File Format                 | GeoTIFF                    |

The output raster was inspected using Rasterio to verify its coordinate reference system, spatial resolution, dimensions, and NoData value.

## 11. Error Handling and Challenges

The batch-processing script was tested with both valid and invalid inputs.

### Deliberately Invalid Raster

A test file named `invalid_dem.txt` was created inside the Week 13 `test_inputs` folder.

The file contained ordinary text instead of valid raster data.

Rasterio rejected the file because it was not recognised as a supported raster format.

This confirmed that the script could capture an invalid input without terminating the entire batch.

### DEM Tile Without Spatial Overlap

The second DEM tile, `n07_e004_1arc_v3.tif`, failed during clipping because its raster extent did not overlap the Ibadan North boundary.

The error was captured and recorded in the processing log and summary CSV.

### Processing Outcome

Despite these failures, the first DEM tile was successfully processed.

This demonstrated that the implemented error-handling mechanism allows the batch process to continue when individual inputs fail.

## 12. Data Preservation and Output Management

Data preservation was an important consideration throughout this project.

The original DEM raster tiles and administrative boundary datasets remain untouched in their raw data directory.

Newly reprojected and clipped DEM outputs are stored in a separate folder:

`data/processed/week13_dem_batch/`

This folder keeps the Week 13 outputs separate from existing processed rasters and other project results.

The script uses:

```python
OVERWRITE = False
```

By default, existing output files are skipped to prevent accidental overwriting.

This approach supports reproducibility, organised data management, and the preservation of previously processed datasets.

## 13. Conclusion

This independent challenge demonstrates how Python can be used to automate repetitive GIS raster-processing tasks.

Using Rasterio and GeoPandas, multiple DEM tiles were identified, reprojected to EPSG:32631, and clipped to the Ibadan North LGA boundary.

The implementation of custom functions, sorted file processing, exception handling, logging, and CSV reporting made the workflow more organised and reliable.

The successful processing of the first DEM tile, alongside the controlled handling of failed inputs, demonstrates the value of batch processing for managing geospatial datasets efficiently.

The workflow also preserves the original raw datasets and existing processed outputs by saving new results in a dedicated directory.
