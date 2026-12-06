# My Geodev-lab-project

GIS-Based Analysis and Mapping of Steep-Slope Terrain in Ibadan North Local Government Area, Oyo State.

This project is being built over twelve months with GeoDev Lab Africa, Cohort One.

## Project Overview

This project uses GIS and elevation (DEM) data to identify and map out areas with steep slopes in Ibadan North LGA, Oyo State. The analysis will show where steep terrain is located and how it is spread across the area. The results can help support better land-use planning, safer development, and environmental management, especially in areas where steep slopes may increase the risk of erosion and surface runoff.

See [project-brief.md](Project-Brief.md) for the full brief.

See [Data-Notes.md](Data-Notes.md) for Dataset sources, validation, and observations.

See [Data-Preparation.md](Data-Preparation.md) for data preparation process.

See [Month-1-Summary.md](Month-1-Summary.md) Summary of the work completed during Month 1.

## Month 2: Development of environment and early Python

-Week 5: [hello.py](hello.py) setup Python, VS Code and the terminal. hello.py runs.

-Week 6: [check.py](check.py) setup the project with UV and added pandas. Check.py prints the pandas version.

-Week 7: [analyse.py](analyse.py) analyse.py reads wards.csv, converts each area and classifies each ward.

-Week 8: [inspect_data.py](inspect_data.py) inspect_data.py summarises area_km2 and count in my Ibadan North 50m waterways buffer dataset (waterways_buffer_50m.csv).

-Week 9: [summary.py](summary.py) Refactored my Python code into reusable functions to summarise multiple columns in my Ibadan North 50m waterways buffer dataset.

### Month 2 Reflection

This month helped me understand how Python can be used to organise, process and analyse GIS data. One idea that finally clicked for me was breaking code into smaller, reusable functions and using loops to process multiple columns. I am still improving my understanding of function arguments and how data moves between functions. My capstone project allowed me to generate statistical summaries of my Ibadan North 50m waterways buffer dataset, demonstrating how Python can support and improve my GIS analysis.

## Month 3: Geospatial Python and Automation

- **Week 10: GeoPandas.** Loaded, checked, joined and mapped my Ibadan North LGA boundary and 50 m waterway buffer layers in code. [View Week 10 README](month-03/week-10/README.md)

- **Week 11: Coordinate Reference Systems and Spatial Operations in Code.** Reprojected my layers to EPSG:32631, calculated polygon areas, counted points within buffer polygons, and measured nearest distances to waterway buffers.[View Week 11 README](month-03/week-11/README.md)

- **Week 12: Raster Analysis and Terrain Slope.** Inspected a DEM, calculated terrain slope in degrees, clipped the slope raster to Ibadan North, and calculated mean slope for the 12 wards. [View Week 12 README](month-03/week-12/README.md)

- **Week 13: Batch Processing and Automation.** Developed a Python batch-processing script (`my_batch.py`) to reproject DEM tiles to EPSG:32631, clip them to the Ibadan North LGA boundary, and generate processing logs and CSV summaries with error handling. [View Week 13 README](month-03/week-13/README.md)
