### **Data Note**

##### **GRID3 NGA LGA Boundaries 2**

Source: https://data.grid3.org/

Downloaded : 04/09/2026

Consist of 774 features , polygons

Columns: Lga_name(Ibadan North), State (Oyo)

No nulls in my Lga_name

It covers my Lga_name fully

&#x20;

##### **OSM Data, Extracted via OpenStreetMap**

| **Data**  | **Geometry** | **Rows / Features** | **Query**                                                 | **Extracted Date** | **Remarks**                                                                                                                                                                        |
| --------- | ------------ | ------------------- | --------------------------------------------------------- | ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| High_way  | Line         | 6173                | High_way = Any roads, within Ibadan North L.G.A           | 11/09/2026         | Contains missing values in fields such as "surface", "lanes", "name", "bridge", "width", and "layer". However, it has very good data coverage.                                     |
| High_way  | Point        | 99                  | High_way = Any roads, within Ibadan North L.G.A           | 11/09/2026         | Contains missing values in fields such as "name", "barrier", and "access". Coverage is limited.                                                                                    |
| Water_way | Line         | 273                 | Water_way = Rivers / Streams, within Ibadan North L.G.A   | 11/09/2026         | Contains missing values in fields such as "gns_id", "layer", and "name". However, it has very good data coverage.                                                                  |
| Water_way | Point        | 3                   | Water_way = Rivers / Streams, within Ibadan North L.G.A   | 11/09/2026         | Contains some missing values, particularly in fields such as "level" and "ford". Very limited coverage .                                                                           |
| Land_use  | Line         | 2                   | Land_use = The use of land, within Ibadan North L.G.A     | 11/09/2026         | Contains no significant missing values. However, the dataset is small, so its coverage may not be sufficient to represent the area completely or accurately.                       |
| Land_use  | Point        | 3                   | Land_use = The use of land, within Ibadan North L.G.A     | 11/09/2026         | Contains some missing values in fields such as "barrier", "access", and "crossing". Very limited coverage.                                                                         |
| Land_use  | Polygon      | 30                  | Land_use = The use of land, within Ibadan North L.G.A     | 11/09/2026         | Contains missing values in fields such as "place", "description", "addr_street", "addr_city", "type", and "name". The dataset has good coverage, but the coverage is not complete. |
| Building  | Line         | 50                  | Building = The Buildings, within Ibadan North L.G.A       | 11/09/2026         | Contains missing values in fields such as "name", "operator", and "wheelchair". Very limited coverage.<br />                                                                       |
| Building  | Point        | 18                  | Building = The Buildings, within Ibadan North L.G.A       | 11/09/2026         | Contains missing values in fields such as "description", "addr_street", "name", and "amenity". Very limited coverage.                                                              |
| Building  | Polygon      | 122684              | Building = The Buildings, within Ibadan North L.G.A       | 11/09/2026         | Contains missing values in fields such as "roof_shape", "name", "healthcare", and "religion". However, it has very good data coverage.                                             |
| Place     | Point        | 15                  | Place = The area of settlement, within Ibadan North L.G.A | 11/09/2026         | Contains missing values in fields such as "gns_id" and "gns_dsg". Very limited coverage.<br />                                                                                     |
| Place     | Polygon      | 1                   | Place = The area of settlement, within Ibadan North L.G.A | 11/09/2026         | The available data falls outside the Area of Interest (AOI), so there is no useful coverage for the study area.                                                                    |

#### **GRID3 NGA Operational Wards V3 0 — Ibadan North**

Source: [https://data.grid3.org/](https://data.grid3.org/)

Downloaded: 04/09/2026

Features: 12 ward polygons.

Geometry: MultiPolygon.

CRS: EPSG:4326 (WGS 84).

Fields: `country`, `iso3`, `state`, `statecode`, `lga`, `lga_alt_na`, `ward`, `ward_alt_n`, `ward_v1_gr`, `ward_in_gr`, `multipart_`, `source`, `date`, `area_sqkm`, `geometry`.

Remarks: The dataset contains the 12 wards of Ibadan North. The original ward boundaries were preserved in `data/raw/`. A copy was reprojected to EPSG:32631 (WGS 84 / UTM Zone 31N) and saved in `data/processed/` for slope clipping and zonal mean slope analysis.

---

#### **USGS Digital Elevation Model (DEM)**

Source: USGS

Downloaded: 04/09/2026

Raster dimensions: 271 columns × 308 rows.

Resolution: Approximately 30.67 m.

CRS: EPSG:32631 (WGS 84 / UTM Zone 31N).

Data type: Float32.

NoData value: -9999.

Remarks: The DEM was used to calculate terrain slope in degrees for Ibadan North. The available tile does not necessarily cover the entire study area. Areas without elevation data may result in NoData cells. Additional tiles were not mosaicked, in accordance with the Week 12 learning instructions.
