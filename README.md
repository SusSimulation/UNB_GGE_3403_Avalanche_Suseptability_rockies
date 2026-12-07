# Alberta Avalanche Susceptibility & Transportation Risk Analysis

## Project Overview

Project Members: 
Vincent Desjardins,
Onin Casey-Tanner, &
Jasper Clark

Avalanches represent a significant natural hazard in the mountainous regions of Alberta, posing risks to transportation infrastructure, economic activity, and public safety.

This project uses a **raster-based Geographic Information System (GIS) approach** to identify areas susceptible to avalanche occurrence within a selected region of the Alberta Rocky Mountains.

Using a Digital Elevation Model (DEM), slope angles are derived and analyzed to identify terrain characteristics commonly associated with avalanche initiation. Areas within critical slope ranges are classified into **high and medium avalanche susceptibility zones**.

To evaluate potential impacts on transportation infrastructure, roadway data are incorporated into the analysis. Buffer zones are generated around major roads and intersected with the avalanche susceptibility model to identify transportation corridors potentially vulnerable to avalanche activity.

The resulting spatial analysis highlights areas where avalanche hazards may affect road safety and accessibility, demonstrating the application of GIS raster modeling in:

- Natural hazard assessment
- Transportation planning and infrastructure protection
- Emergency preparedness and risk mitigation
- Identification of potentially suitable avalanche control locations

---

## Methodology

The project follows a raster-based GIS workflow:

1. **Data Acquisition** – Obtain elevation data (DEM) and transportation network data.
2. **Terrain Analysis** – Derive slope angles from the DEM.
3. **Susceptibility Classification** – Classify terrain into medium and high avalanche susceptibility zones based on slope characteristics.
4. **Roadway Analysis** – Generate buffer zones around major transportation corridors.
5. **Spatial Intersection** – Overlay avalanche susceptibility zones with roadway buffers to identify potentially vulnerable transportation corridors.
6. **Final Analysis** – Identify and visualize areas of potential avalanche-related transportation risk.

---

## Data Sources & References

### Elevation & Transportation Data

- **Natural Resources Canada (NRCan)** – [Canadian Digital Elevation Model (CDEM)](https://natural-resources.canada.ca/science-data/science-research/geomatics/topographic-information/geospatial-data-services/canadian-digital-elevation-model-cdem)
- **Alberta Transportation** – Road Network Data, available through the [Open Government Portal](https://open.alberta.ca/)

### Avalanche Research & Terrain Classification

- [Avalanche Canada – Types of Avalanches](https://avysavvy.avalanche.ca/en-ca/types-of-avalanches)
- [PisteHors – Avalanche Slope Steepness](https://pistehors.com/backcountry/wiki/Avalanches/Slope-Steepness)
- [Avalanche Canada – Avalanche Terrain Maps](https://avalanche.ca/)

### Avalanche Forecast Regions

- [Avalanche Canada – Forecast Polygons (GitHub)](https://github.com/avalanche-canada/forecast-polygons) – Geospatial definitions of subregions used in Canadian public avalanche forecasts.

### Rogers Pass & Avalanche Control

- [Government of Canada – Operation PALACI](https://www.canada.ca/en/department-national-defence/services/operations/military-operations/current-operations/operation-palaci.html)
- [Unofficial Networks – Canadian Military and Rogers Pass Artillery](https://unofficialnetworks.com/2026/03/25/canadian-military-rogers-pass-artillery/)
- [Jackson Hole News & Guide – Rogers Pass Avalanche Program](https://www.jhnewsandguide.com/news/environmental/snowsheds-are-just-one-part-of-rogers-pass-extensive-avalanche-program/article_cc836cf5-f2c1-59de-bbe4-0564b91753f4.html)

---

## Project Files & Availability

The analysis was developed using **ArcGIS Pro and Python** for geospatial processing and raster analysis.

I can provide either of the following upon request:

- **Python Implementation:** Scripts used to perform the geospatial analysis and processing.
- **ArcGIS Pro Project:** The original ArcGIS Pro project file (`.aprx`), including the associated GIS workspace and spatial analysis outputs.

If you would prefer to examine the actual ArcGIS Pro project rather than the Python scripts, feel free to reach out.

---

## Data
[Download the ArcGIS project here](PASTE-YOUR-LINK-HERE)

Click Download, open the .ppkx file in ArcGIS Pro, then run the model from Toolboxes.

## Disclaimer

This project is intended for educational and analytical purposes. The resulting susceptibility zones represent terrain-based indicators of potential avalanche occurrence and should not be interpreted as official avalanche forecasts or real-time hazard assessments.
