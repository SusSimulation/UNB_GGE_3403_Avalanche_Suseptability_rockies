# Avalanche Susceptibility & Transportation Risk Analysis

**Project members:** Vincent Desjardins, Onin Casey-Tanner, and Jasper Clark

This project flags road segments with **high or medium avalanche susceptibility** in ArcGIS Pro.

| Stage | Link |
|---|---|
| **Universal design (final)** | [Avalanche_Road_Tool.pyt](https://github.com/SusSimulation/UNB_GGE_3403_Avalanche_Suseptability_rockies/blob/main/Avalanche_Road_Tool.pyt) |
| **Prototype** | [TROVE (ArcGIS Online, about 6 GB)](https://unbgis.maps.arcgis.com/home/item.html?id=d5f7a8bab8ce46b097762f20bb347dfb#overview) |

## Universal Design

A Python toolbox that takes **4 inputs** and outputs the flagged roads, plus the avalanche paths that reach them.

| # | Input | Type |
|---|---|---|
| 1 | **DEM** | Raster, projected in metres, 10–30 m cells |
| 2 | **Snow data** | Raster, [IMS satellite snow map](https://usicecenter.gov/Products/ImsData) (class 4 = snow) |
| 3 | **Roads** | Line features |
| 4 | **Region** | Polygon features |

**To use:** in the ArcGIS Pro Catalog pane, right-click **Toolboxes** > **Add Toolbox**, select the file, and run **Flag Avalanche Roads**.

### What It Accounts For

- **Slope angle:** 34–45° for high, 28–55° for medium
- **Snow cover:** only snow-covered slopes can release
- **Start-zone size:** ignores areas under 5,000 m²
- **Flow direction:** snow follows the terrain, spreads, and keeps its momentum
- **Runout distance:** 1.9 × vertical drop for high, 2.2 × for medium

### Constraints

- Does not account for forest cover, snow depth, wind, or road protection such as tunnels and snow sheds
- Tuned for the Canadian Rockies, so other regions are less certain
- Snow data is coarse (1–4 km) and shows a single day
- Not an avalanche forecast; for educational use only

## Prototype

The first version, a ModelBuilder workflow limited to the Alberta Rockies. It used fixed buffers instead of flow direction.

<img width="638" height="743" alt="Screenshot 2026-12-06 222254" src="https://github.com/user-attachments/assets/0cb3136a-6fe8-4b34-a0be-44ae058843b7" />

*Figure 1. Study area in the Alberta Rockies. Black outlines show the subregions, green lines show the roads, and grey shading shows the elevation model (DEM).*

<img width="1269" height="744" alt="Screenshot 2026-12-06 220738" src="https://github.com/user-attachments/assets/e48afacd-1fe5-4ea0-8a4d-678391f8a3b2" />

*Figure 2. ModelBuilder workflow used in the prototype.*

## Sources

### Data

- **Weather (snow):** U.S. National Ice Center, [IMS Daily Snow and Ice Data](https://usicecenter.gov/Products/ImsData)
- **Alberta DEM (25 m):** [Altalis](https://www.altalis.com/map;gid=147)
- **Canadian DEM:** Natural Resources Canada, [CDEM](https://natural-resources.canada.ca/science-data/science-research/geomatics/topographic-information/geospatial-data-services/canadian-digital-elevation-model-cdem)
- **Yukon DEM:** Polar Geospatial Center, [ArcticDEM](https://www.pgc.umn.edu/data/arcticdem/)
- **Alberta roads:** Open Government Portal, [National Road Network](https://open.canada.ca/data/en/dataset/3d282116-e556-400c-9306-ca1a3cada77f/resource/ae18b505-205b-4095-9879-0f6acbf1ad0c)
- **Regions:** Avalanche Canada, [Forecast Polygons](https://github.com/avalanche-canada/forecast-polygons)

### Universal Design Research

- Sykes et al. (2024), slope and runout angles tuned at Bow Summit, Banff: [NHESS 24](https://doi.org/10.5194/nhess-24-947-2024)
- Sykes et al. (2022), avalanche release areas in British Columbia: [NHESS 22](https://doi.org/10.5194/nhess-22-3247-2022)
- Perla (1978), measured slab avalanche slopes: [Journal of Glaciology 20](https://www.cambridge.org/core/product/CDD30F37B03D92E3341D915326B68AF0/core-reader)
- McClung (2013), avalanche slope angles from field data: [Natural Hazards](https://doi.org/10.1007/s11069-013-0771-2)
- McClung, Mears & Schaerer (1989), runout angles in the Canadian Rockies: [Annals of Glaciology 13](https://www.cambridge.org/core/product/61EB34775C30A11F32E78AC105DF3906/core-reader)
- Schweizer & Lütschg (2000), typical slab size: [ISSW 2000](https://www.slf.ch/fileadmin/user_upload/WSL/Mitarbeitende/schweizj/Schweizer_Lutschg_SkierAvalanches_ISSW2000.pdf)
- D'Amboise et al. (2022), Flow-Py flow direction model: [GMD 15](https://doi.org/10.5194/gmd-15-2423-2022), [code](https://github.com/avaframe/FlowPy)
- Toft et al. (2024), AutoATES v2.0: [NHESS 24](https://doi.org/10.5194/nhess-24-1779-2024), [code and Bow Summit test data](https://github.com/AutoATES/AutoATES-v2.0)
- National Snow and Ice Data Center, IMS snow class documentation: [G02156](https://nsidc.org/data/g02156)

### Avalanche Background

- Avalanche Canada: [Types of Avalanches](https://avysavvy.avalanche.ca/en-ca/types-of-avalanches)
- Avalanche Canada: [Avalanche Terrain Maps](https://avalanche.ca/)
- Parks Canada: [Avalanche Terrain Maps](https://parks.canada.ca/pn-np/mtn/securiteenmontagne-mountainsafety/avalanche/terrainsav-avterrain)
- PisteHors: [Slope Steepness](https://pistehors.com/backcountry/wiki/Avalanches/Slope-Steepness)

### Rogers Pass & Avalanche Control

- Government of Canada: [Operation PALACI](https://www.canada.ca/en/department-national-defence/services/operations/military-operations/current-operations/operation-palaci.html)
- Unofficial Networks: [Canadian Military and Rogers Pass Artillery](https://unofficialnetworks.com/2026/03/25/canadian-military-rogers-pass-artillery/)
- Jackson Hole News & Guide: [Rogers Pass Avalanche Program](https://www.jhnewsandguide.com/news/environmental/snowsheds-are-just-one-part-of-rogers-pass-extensive-avalanche-program/article_cc836cf5-f2c1-59de-bbe4-0564b91753f4.html)
