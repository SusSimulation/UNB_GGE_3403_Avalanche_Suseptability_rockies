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
| 2 | **Snow data** | Raster, IMS satellite snow map (class 4 = snow) |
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
