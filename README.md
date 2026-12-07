# Alberta Avalanche Susceptibility & Transportation Risk Analysis

**Project members:** Vincent Desjardins, Onin Casey-Tanner, and Jasper Clark


## Project Overview

Avalanches represent a significant natural hazard in the mountainous regions of Alberta, posing risks to transportation infrastructure, economic activity, and public safety.

This project uses a **raster-based Geographic Information System (GIS) approach** to identify areas susceptible to avalanche occurrence within a selected region of the Alberta Rocky Mountains.

Using a Digital Elevation Model (DEM), slope angles are derived and analyzed to identify terrain characteristics commonly associated with avalanche initiation. Areas within critical slope ranges are classified into **high and medium avalanche susceptibility zones**.

To evaluate potential impacts on transportation infrastructure, roadway data are incorporated into the analysis. Buffer zones are generated around major roads and intersected with the avalanche susceptibility model to identify transportation corridors potentially vulnerable to avalanche activity.

The resulting spatial analysis highlights areas where avalanche hazards may affect road safety and accessibility, demonstrating the application of GIS raster modeling in:

- Natural hazard assessment
- Transportation planning and infrastructure protection
- Emergency preparedness and risk mitigation
- Identification of potentially suitable avalanche control locations

## Methodology

1. **Data Acquisition:** Obtain elevation data (DEM) and transportation network data.
2. **Terrain Analysis:** Derive slope angles from the DEM.
3. **Susceptibility Classification:** Classify terrain into medium and high avalanche susceptibility zones based on slope characteristics.
4. **Roadway Analysis:** Generate buffer zones around major transportation corridors.
5. **Spatial Intersection:** Overlay avalanche susceptibility zones with roadway buffers to identify potentially vulnerable transportation corridors.
6. **Final Analysis:** Identify and visualize areas of potential avalanche-related transportation risk.

## Study Area

<img width="638" height="743" alt="Screenshot 2026-12-06 222254" src="https://github.com/user-attachments/assets/0cb3136a-6fe8-4b34-a0be-44ae058843b7" />

*Figure 1. Study area in the Alberta Rockies, covering parts of Banff National Park and Kananaskis Country. Black outlines show the subregions, green lines show the roads, and grey shading shows the elevation model (DEM).*

## ArcGIS Model

<img width="1269" height="744" alt="Screenshot 2026-12-06 220738" src="https://github.com/user-attachments/assets/e48afacd-1fe5-4ea0-8a4d-678391f8a3b2" />

*Figure 2. ModelBuilder workflow used in the analysis.*

| Model section | What it does |
|---|---|
| **Inputs and Initialization** | Loads the DEM, coverage data, and road segments, then buffers the roads and clips the DEM to that area |
| **Line to Point** | Converts the roads to points with elevation values |
| **Elevation Check** | Finds terrain that is higher than the nearest road |
| **Orientation Check** | Finds slopes that face the road |
| **Slope Checks** | Sorts slopes into general target, high, and low classes |
| **Weather Check** | Finds areas that meet the weather criteria |
| **Final Buffer Creation** | Combines the checks into high-risk and mid-risk zones, then buffers them |
| **Road Assessment** | Identifies high-risk and mid-risk road sections |

## Project Files & Data

The analysis was developed using **ArcGIS Pro and Python**.

- **Python scripts:** Included in this repository.
- **ArcGIS Pro project and data:** [Download the project package (.ppkx)](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb). It is hosted on ArcGIS Online because it is too large for GitHub (about 6 GB).
### How to use

1. Open the link above and click **Download**.
2. Open the `.ppkx` file in ArcGIS Pro.
3. In the Catalog pane, open **Toolboxes** and run the model.

## Data Sources & References

### Elevation & Transportation Data

- Natural Resources Canada (NRCan): [Canadian Digital Elevation Model (CDEM)](https://natural-resources.canada.ca/science-data/science-research/geomatics/topographic-information/geospatial-data-services/canadian-digital-elevation-model-cdem)
- Alberta Transportation: Road Network Data, available through the [Open Government Portal](https://open.alberta.ca/)

### Avalanche Research & Terrain Classification

- Avalanche Canada: [Types of Avalanches](https://avysavvy.avalanche.ca/en-ca/types-of-avalanches)
- Avalanche Canada: [Avalanche Terrain Maps](https://avalanche.ca/)
- PisteHors: [Avalanche Slope Steepness](https://pistehors.com/backcountry/wiki/Avalanches/Slope-Steepness)

### Avalanche Forecast Regions

- Avalanche Canada: [Forecast Polygons (GitHub)](https://github.com/avalanche-canada/forecast-polygons), geospatial definitions of subregions used in Canadian public avalanche forecasts

### Rogers Pass & Avalanche Control

- Government of Canada: [Operation PALACI](https://www.canada.ca/en/department-national-defence/services/operations/military-operations/current-operations/operation-palaci.html)
- Unofficial Networks: [Canadian Military and Rogers Pass Artillery](https://unofficialnetworks.com/2026/03/25/canadian-military-rogers-pass-artillery/)
- Jackson Hole News & Guide: [Rogers Pass Avalanche Program](https://www.jhnewsandguide.com/news/environmental/snowsheds-are-just-one-part-of-rogers-pass-extensive-avalanche-program/article_cc836cf5-f2c1-59de-bbe4-0564b91753f4.html)

## Disclaimer

This project is intended for educational and analytical purposes. The resulting susceptibility zones represent terrain-based indicators of potential avalanche occurrence and should not be interpreted as official avalanche forecasts or real-time hazard assessments.
