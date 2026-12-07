# Alberta Avalanche Susceptibility & Transportation Risk Analysis

**Project members:** Vincent Desjardins, Onin Casey-Tanner, and Jasper Clark


## Project Overview

Avalanches represent a significant natural hazard in mountainous regions, posing risks to transportation infrastructure, economic activity, and public safety.

This project uses a **raster-based Geographic Information System (GIS) approach** to flag road segments with **high or medium avalanche susceptibility**. It progressed from a prototype built for the Alberta Rockies to a universal tool designed to work in any region with suitable data:

| Stage | Link | Scope |
|---|---|---|
| **Universal design (final)** | [Download the project package (.ppkx)](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb) | Any region, 4 inputs |
| **Prototype** | [See below](#prototype) | Alberta Rockies study area only |
| **Presentation** | [`Avalanche_Workflow_Presentation_Jasper_Onin_Vincent.pptx`](Avalanche_Workflow_Presentation_Jasper_Onin_Vincent.pptx) | Covers the prototype |

## Universal Design

**[Download the project package (.ppkx)](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb)**. It is hosted on ArcGIS Online because it is too large for GitHub (about 6 GB).

The package contains the full universal design, a Python tool that takes **4 inputs** and outputs the flagged road segments, plus the avalanche paths that reach them.

### Inputs

| # | Input | Type | Requirements |
|---|---|---|---|
| 1 | **DEM** | Raster | Projected coordinate system in metres, 10–30 m cells |
| 2 | **Satellite snow data** | Raster | IMS daily snow map; only class 4 (snow-covered land) is used |
| 3 | **Roads** | Line features | Roads to check |
| 4 | **Region** | Polygon features | Area to analyze |

### Methodology

1. **Clip:** Keep the roads inside the region.
2. **Start Zones:** Find snow-covered slopes steep enough to release.
3. **Flow Direction:** Route the snow downhill, with spreading and momentum, until it runs out of energy.
4. **Flag Roads:** Mark each road segment an avalanche can reach.

| Susceptibility | Start-zone slope | Runout angle | Reach |
|---|---|---|---|
| **High** | 34–45° | 28° | 1.9 × vertical drop |
| **Medium** | 28–55° | 24° | 2.2 × vertical drop |

### How to use

1. Open the link above and click **Download**.
2. Open the `.ppkx` file in ArcGIS Pro.
3. In the Catalog pane, open **Toolboxes**, then run **Flag Avalanche Roads** with the 4 inputs.

## Prototype

The first version was a ModelBuilder workflow. It combined slope, elevation, orientation, and snow checks, then used fixed buffers (500 m high, 1000 m medium) to flag roads. The universal design replaces the orientation check and buffers with flow direction and runout angles.

### Study Area

<img width="638" height="743" alt="Screenshot 2026-12-06 222254" src="https://github.com/user-attachments/assets/0cb3136a-6fe8-4b34-a0be-44ae058843b7" />

*Figure 1. Study area in the Alberta Rockies, covering parts of Banff National Park and Kananaskis Country. Black outlines show the subregions, green lines show the roads, and grey shading shows the elevation model (DEM).*

### ArcGIS Model

<img width="1269" height="744" alt="Screenshot 2026-12-06 220738" src="https://github.com/user-attachments/assets/e48afacd-1fe5-4ea0-8a4d-678391f8a3b2" />

*Figure 2. ModelBuilder workflow used in the prototype.*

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

## Data Sources & References

### Elevation, Transportation & Snow Data

- Natural Resources Canada (NRCan): [Canadian Digital Elevation Model (CDEM)](https://natural-resources.canada.ca/science-data/science-research/geomatics/topographic-information/geospatial-data-services/canadian-digital-elevation-model-cdem)
- Altalis: [Alberta 25 m DEM](https://www.altalis.com/map;gid=147)
- Alberta Transportation: Road Network Data, available through the [Open Government Portal](https://open.alberta.ca/)
- U.S. National Ice Center: [IMS daily snow and ice data](https://usicecenter.gov/Products/ImsData)

### Universal Design Parameters

- Sykes et al. (2024): [Avalanche terrain mapping validated in western Canada](https://doi.org/10.5194/nhess-24-947-2024)
- McClung, Mears & Schaerer (1989): [Extreme avalanche run-out from four mountain ranges](https://www.cambridge.org/core/product/61EB34775C30A11F32E78AC105DF3906/core-reader)
- Perla (1978): [Slab-avalanche measurements](https://www.cambridge.org/core/product/CDD30F37B03D92E3341D915326B68AF0/core-reader)
- McClung (2013): [Avalanche slope angles from field data](https://doi.org/10.1007/s11069-013-0771-2)
- D'Amboise et al. (2022): [Flow-Py avalanche flow model](https://doi.org/10.5194/gmd-15-2423-2022)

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

This project is intended for educational and analytical purposes. The resulting susceptibility zones represent terrain-based indicators of potential avalanche occurrence and should not be interpreted as official avalanche forecasts or real-time hazard assessments. The universal design's settings are tuned for the Canadian Rockies and do not account for forest cover.
