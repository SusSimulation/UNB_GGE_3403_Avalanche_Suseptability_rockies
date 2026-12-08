# Alberta Rockies Avalanche Susceptibility Analysis (Prototype)

**Project members:** Vincent Desjardins, Onin Casey-Tanner, and Jasper Clark

This is the first version of the project, a ModelBuilder workflow in ArcGIS Pro limited to the Alberta Rockies. It flags road segments with **high or medium avalanche susceptibility**, using fixed buffers instead of flow direction.

| Version | Link |
|---|---|
| **Prototype** | [TROVE (ArcGIS Online, about 5 GB)](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb#overview) |
| **Universal design (final)** | [Northern Hemisphere README](https://github.com/SusSimulation/UNB_GGE_3403_Avalanche_Suseptability_rockies) |

## Study Area

<img width="638" height="743" alt="Map of the prototype study area in Banff National Park and Kananaskis Country" src="https://github.com/user-attachments/assets/0cb3136a-6fe8-4b34-a0be-44ae058843b7" />

*Figure 1. Study area in the Alberta Rockies, covering parts of Banff National Park and Kananaskis Country. Black outlines show the subregions, green lines show the roads, and grey shading shows the elevation model (DEM).*

## How It Works

The model looks for slopes that are steep, covered in snow, higher than the nearest road, and facing it. It draws a buffer around those slopes and flags any road inside.

<img width="1269" height="744" alt="ModelBuilder workflow used in the prototype" src="https://github.com/user-attachments/assets/e48afacd-1fe5-4ea0-8a4d-678391f8a3b2" />

*Figure 2. ModelBuilder workflow used in the prototype.*

| Model section | What it does |
|---|---|
| **Inputs and Initialization** | Loads the DEM, snow data, and roads, then keeps the terrain within 4 km of a road |
| **Line to Point** | Converts the roads to points with elevations |
| **Elevation Check** | Finds terrain higher than the nearest road |
| **Orientation Check** | Finds slopes that face the nearest road, within 45° |
| **Slope Checks** | Sorts slopes into high (35–45°) and medium (25–35° and 45–55°) |
| **Weather Check** | Finds snow-covered areas (IMS class 4) |
| **Final Buffer Creation** | Combines the checks into risk zones, then buffers them by 500 m for high and 1,000 m for medium |
| **Road Assessment** | Flags the roads inside each buffer |

## How to Use It

1. Open [TROVE](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb#overview) and click **Download**.
2. Open the `.ppkx` file in ArcGIS Pro.
3. In the Catalog pane, open **Toolboxes** and run the model. It needs the Spatial Analyst and 3D Analyst extensions.

## What Changed in the Final Version

| | Prototype | Final version |
|---|---|---|
| **Area** | Alberta Rockies | Anywhere in the Northern Hemisphere |
| **Avalanche reach** | Fixed buffers: 500 m for high, 1,000 m for medium | Follows the terrain: 1.9 × vertical drop for high, 2.2 × for medium |
| **Slope angle** | 35–45° for high, 25–35° and 45–55° for medium | 34–45° for high, 28–55° for medium |
| **Built with** | ModelBuilder | Python toolbox |

## Constraints

- Covers only the study area in Figure 1
- Snow data shows a single day, November 22, 2026
- Does not account for forest cover, snow depth, wind, or road protection such as tunnels and snow sheds
- Not an avalanche forecast; for educational use only

## Sources

### Data

- **Weather (snow):** U.S. National Ice Center, [IMS Daily Snow and Ice Data](https://usicecenter.gov/Products/ImsData)
- **Snow classes:** National Snow and Ice Data Center, [G02156](https://nsidc.org/data/g02156)
- **Alberta DEM (25 m):** [Altalis](https://www.altalis.com/map;gid=147)
- **Canadian DEM:** Natural Resources Canada, [CDEM](https://open.canada.ca/data/en/dataset/7f245e4d-76c2-4caa-951a-45d1d2051333) and [GEO.ca](https://natural-resources.canada.ca/science-data/data-analysis/geoca)
- **Alberta roads:** Statistics Canada, [National Road Network](https://open.canada.ca/data/en/dataset/3d282116-e556-400c-9306-ca1a3cada77f/resource/ae18b505-205b-4095-9879-0f6acbf1ad0c) (Open Government Portal)
- **Regions:** Avalanche Canada, [Forecast Polygons](https://github.com/avalanche-canada/forecast-polygons)
- **Basemap:** Esri, [World Topographic Map](https://goto.arcgis.com/vector/World_Topographic_Map)

Contains information licensed under the [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada) and the [Open Government Licence – Alberta](https://open.alberta.ca/licence).

### Software

- Esri: [ArcGIS Pro](https://www.esri.com/en-us/arcgis/products/arcgis-pro/overview)

### Avalanche Background

- Avalanche Canada: [Types of Avalanches](https://avysavvy.avalanche.ca/en-ca/types-of-avalanches)
- Avalanche Canada: [Avalanche Terrain Maps](https://avalanche.ca/)
- Parks Canada: [Avalanche Terrain Maps](https://parks.canada.ca/pn-np/mtn/securiteenmontagne-mountainsafety/avalanche/terrainsav-avterrain)
- PisteHors: [Slope Steepness](https://pistehors.com/backcountry/wiki/Avalanches/Slope-Steepness)

### Rogers Pass & Avalanche Control

- Government of Canada: [Operation PALACI](https://www.canada.ca/en/department-national-defence/services/operations/military-operations/current-operations/operation-palaci.html)
- Unofficial Networks: [Canadian Military and Rogers Pass Artillery](https://unofficialnetworks.com/2026/03/25/canadian-military-rogers-pass-artillery/)
- Jackson Hole News & Guide: [Rogers Pass Avalanche Program](https://www.jhnewsandguide.com/news/environmental/snowsheds-are-just-one-part-of-rogers-pass-extensive-avalanche-program/article_cc836cf5-f2c1-59de-bbe4-0564b91753f4.html)
