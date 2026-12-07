# -*- coding: utf-8 -*-
"""
AVALANCHE ROAD TOOL  (ArcGIS Pro Python toolbox)

Inputs    1. DEM                    10-30 m cells, metres
          2. Satellite snow raster  IMS daily map; only class 4 (snow-covered land) is used
          3. Roads
          4. Region                 polygon layer; select polygons first to run only those
Outputs   Road segments flagged High or Medium, and the avalanche paths that reach them

How it works
  1. Keep the roads that are inside the region.
  2. Find start zones: snow-covered slopes steep enough to release.
  3. Slide the snow downhill. It follows the terrain, spreads, keeps its momentum, and stops
     when it runs out of energy.
  4. Flag the road wherever a slide reaches it.

  High    a prime start zone (HIGH_SLOPE) reaches the road within the HIGH_RUNOUT angle
  Medium  any start zone (MEDIUM_SLOPE) reaches the road within the MEDIUM_RUNOUT angle

This is a terrain screening tool, not an avalanche forecast. It does not know about forest,
snow depth, weather, tunnels or snow sheds.
"""
import os

import arcpy
import numpy as np
from scipy import ndimage

# ---------------------------------------------------------------------------------------------
# SETTINGS   Numbers in [brackets] are the sources listed below.
# ---------------------------------------------------------------------------------------------
# Start-zone slope, degrees
MEDIUM_SLOPE = (28, 55)   # 28: steep-terrain cutoff tuned at Bow Summit, Banff, on a 26 m DEM [1];
                          #     release-area tests in BC found 27 [2]
                          # 55: steepest slab release measured in the field [3, 4]
HIGH_SLOPE = (34, 45)     # Slab releases average 38.3, standard deviation 4.8 [3].
                          # 34: one standard deviation below average. 45: kept from our first model

# Runout angle, degrees, from the start zone down to where the snow stops.
# A SMALLER angle runs FARTHER: reach = vertical drop / tan(angle)
HIGH_RUNOUT = 28          # reach 1.9 x drop. Average of 125 extreme (roughly 100-year) paths in the
                          #     Canadian Rockies and Purcells: 27.8 [5]
MEDIUM_RUNOUT = 24        # reach 2.2 x drop. One standard deviation farther: 24.3 [5];
                          #     also the value used for Bow Summit [1]

SEARCH_DISTANCE = 4500    # m around each road. The biggest drop in [5], 1960 m, runs 4400 m at 24
MIN_START_AREA = 5000     # m2. Just above a typical human-triggered slab, 50 x 80 m [6]
SNOW_CLASS = 4            # IMS code for snow-covered land [7]

MIN_FLOW = 0.003          # stop following a branch that carries less than this share of the snow [1]
MAX_ENERGY = 270          # m. Caps how fast a slide can get [1]
MIN_TO_ROAD = 0.1         # draw a path only where at least this share of the snow goes on to a road

# [1] Sykes et al. 2024, Nat. Hazards Earth Syst. Sci. 24, doi:10.5194/nhess-24-947-2024
# [2] Sykes et al. 2022, Nat. Hazards Earth Syst. Sci. 22, doi:10.5194/nhess-22-3247-2022
# [3] Perla 1978, Journal of Glaciology 20 (194 slab slopes)
# [4] McClung 2013, Natural Hazards, doi:10.1007/s11069-013-0771-2
# [5] McClung, Mears & Schaerer 1989, Annals of Glaciology 13
# [6] Schweizer & Lutschg 2000, International Snow Science Workshop
# [7] NSIDC, IMS Daily Northern Hemisphere Snow and Ice Analysis, G02156
# [8] D'Amboise et al. 2022, Geosci. Model Dev. 15, doi:10.5194/gmd-15-2423-2022 (Flow-Py)

BLOCK = 25000             # m. Roads are processed in squares this size to save memory
FIELD = "Susceptibility"

# Eight neighbours in compass order, so k - 1 and k + 1 are always 45 degrees either side of k
NEIGHBOURS = ((0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1))


# ---------------------------------------------------------------------------------------------
# AVALANCHE MODEL   (plain numpy, no ArcGIS)
# ---------------------------------------------------------------------------------------------
def tan(degrees):
    return float(np.tan(np.radians(degrees)))


def start_zones(z, snow, cw, ch):
    """Return two masks: every start zone, and the prime (High) ones."""
    p = np.pad(z, 1, constant_values=np.nan)
    a, b, c = p[:-2, :-2], p[:-2, 1:-1], p[:-2, 2:]
    d, f = p[1:-1, :-2], p[1:-1, 2:]
    g, h, i = p[2:, :-2], p[2:, 1:-1], p[2:, 2:]
    slope = np.hypot((c + 2 * f + i - a - 2 * d - g) / (8 * cw),     # Horn's method, as in the
                     (g + 2 * h + i - a - 2 * b - c) / (8 * ch))     # ArcGIS Slope tool

    start = snow & (slope >= tan(MEDIUM_SLOPE[0])) & (slope <= tan(MEDIUM_SLOPE[1]))
    patch, _ = ndimage.label(start, np.ones((3, 3)))
    big = np.bincount(patch.ravel()) * cw * ch >= MIN_START_AREA
    big[0] = False
    start = big[patch]
    return start, start & (slope >= tan(HIGH_SLOPE[0])) & (slope <= tan(HIGH_SLOPE[1]))


def split(weight, total):
    """Divide each cell's total between its eight neighbours in proportion to weight."""
    s = weight.sum(0)
    return weight * (total / np.where(s > 0, s, 1))


def avalanche_paths(z, cw, ch, start, prime, road):
    """Class of every cell on a path that reaches a road: 0 = none, 1 = Medium, 2 = High.

    Based on the Flow-Py equations [8]. Flow-Py runs one start cell at a time; here all the start
    cells in a 100 m elevation band slide together, which gives nearly the same answer much faster.
    """
    rows, cols = z.shape
    z = np.pad(z, 1, constant_values=np.nan).ravel()      # NoData rim: nothing flows off the edge
    start, prime, road = (np.pad(m, 1).ravel() for m in (start, prime, road))
    step = np.array([[r * (cols + 2) + c] for r, c in NEIGHBOURS])
    dist = np.array([[np.hypot(r * ch, c * cw)] for r, c in NEIGHBOURS], "f4")
    loss = (dist * tan(MEDIUM_RUNOUT)).astype("f4")       # energy lost on each step
    loss_high = (dist * tan(HIGH_RUNOUT)).astype("f4")

    # Snow waiting to move. Energy is a height in metres, -1 where no snow has arrived.
    energy = np.full((8, z.size), -1, "f4")               # by direction of travel
    energy_high = np.full(z.size, -1, "f4")
    mass = np.zeros(z.size, "f4")
    queued = np.zeros(z.size, bool)
    # Share of the snow in each cell that goes on to reach a road
    to_road, to_road_high = np.zeros(z.size, "f4"), np.zeros(z.size, "f4")
    result = np.zeros(z.size, "u1")

    cells = np.flatnonzero(start)
    band = z[cells] // 100
    for b in np.unique(band)[::-1]:                       # highest start zones first
        queue = cells[band == b]
        energy[:, queue], mass[queue], queued[queue] = 0, 1, True
        energy_high[queue[prime[queue]]] = 0
        floor, history = z[queue].max(), []

        # Downhill: move the snow, always from the highest cells first
        while queue.size:
            floor -= 20
            while True:
                ready = z[queue] >= floor
                i = queue[ready]
                if not i.size:
                    break
                queue = [queue[~ready]]
                e, eh, m = energy[:, i], energy_high[i], mass[i]
                energy[:, i], energy_high[i], mass[i], queued[i] = -1, -1, 0, False

                # Energy left on reaching each neighbour: gain the drop, lose the friction
                to = i + step
                drop = z[i] - z[to]
                e_to = np.minimum(e.max(0) + drop - loss, MAX_ENERGY)
                eh_to = np.where(eh >= 0, np.minimum(eh + drop - loss_high, MAX_ENERGY), -1)

                # Direction: steeper neighbours get more snow, and moving snow keeps its heading
                t = drop / dist
                weight = t + np.sqrt(1 + t * t)
                for _ in range(3):                        # to the 8th power
                    weight *= weight
                push = np.where(e >= 0, np.maximum(e, 1), 0)
                weight *= push + 0.707 * (np.roll(push, 1, 0) + np.roll(push, -1, 0))
                weight[~(e_to > 0)] = 0                   # out of energy, or NoData
                share = split(weight, m)
                share[share < MIN_FLOW] = 0
                share = split(share, m)

                for k in range(8):
                    go = share[k] > 0
                    j = to[k, go]
                    energy[k, j] = np.maximum(energy[k, j], e_to[k, go])
                    energy_high[j] = np.maximum(energy_high[j], eh_to[k, go])
                    mass[j] = np.minimum(mass[j] + share[k, go], 1)
                    new = j[~queued[j]]
                    queued[new] = True
                    queue.append(new)
                queue = np.concatenate(queue)
                history.append((i, share / m, eh >= 0, eh_to > 0))

        # Back uphill: how much of the snow in each cell went on to reach a road?
        for i, share, high, high_to in reversed(history):
            to = i + step
            on = np.maximum((share * to_road[to]).sum(0), road[i])
            on_high = np.maximum((share * high_to * to_road_high[to]).sum(0), road[i]) * high
            to_road[i], to_road_high[i] = np.maximum(to_road[i], on), np.maximum(to_road_high[i], on_high)
            result[i] = np.maximum(result[i], np.where(on_high >= MIN_TO_ROAD, 2, on >= MIN_TO_ROAD))
        for i, *_ in history:
            to_road[i] = to_road_high[i] = 0

    return result.reshape(rows + 2, cols + 2)[1:-1, 1:-1]


# ---------------------------------------------------------------------------------------------
# ARCGIS
# ---------------------------------------------------------------------------------------------
def stop(message):
    arcpy.AddError(message)
    raise arcpy.ExecuteError


def read(raster, r0, r1, c0, c1):
    """Rows r0:r1 and columns c0:c1 of a raster as an array."""
    # The quarter-cell nudge stops rounding from shifting the block by one cell
    corner = arcpy.Point(raster.extent.XMin + (c0 + 0.25) * raster.meanCellWidth,
                         raster.extent.YMax - (r1 - 0.25) * raster.meanCellHeight)
    a = arcpy.RasterToNumPyArray(raster, corner, int(c1 - c0), int(r1 - r0))
    return a[0] if a.ndim == 3 else a


def snow_at(snow, sr, x, y):
    """True where the snow raster is class 4. x and y are grids of map coordinates in sr."""
    points = arcpy.Array([arcpy.Point(a, b) for a, b in zip(x.ravel(), y.ravel())])
    points = arcpy.Multipoint(points, sr).projectAs(snow.spatialReference)
    px, py = np.array([(q.X, q.Y) for q in points]).T
    col = np.floor((px - snow.extent.XMin) / snow.meanCellWidth).astype(int)
    row = np.floor((snow.extent.YMax - py) / snow.meanCellHeight).astype(int)
    ok = (row >= 0) & (row < snow.height) & (col >= 0) & (col < snow.width)
    result = np.zeros(x.size, bool)
    if ok.any():
        r, c = row[ok], col[ok]
        block = read(snow, r.min(), r.max() + 1, c.min(), c.max() + 1)
        result[ok] = block[r - r.min(), c - c.min()] == SNOW_CLASS
    return result.reshape(x.shape)


class Toolbox:
    def __init__(self):
        self.label = "Avalanche Road Tool"
        self.alias = "avalanche"
        self.tools = [FlagAvalancheRoads]


class FlagAvalancheRoads:
    def __init__(self):
        self.label = "Flag Avalanche Roads"
        self.description = "Flags road segments that avalanches can reach as High or Medium susceptibility."

    def getParameterInfo(self):
        def param(label, name, kind, shape=None, need="Required", direction="Input"):
            q = arcpy.Parameter(displayName=label, name=name, datatype=kind,
                                parameterType=need, direction=direction)
            if shape:
                q.filter.list = [shape]
            return q

        return [param("1. DEM", "dem", "GPRasterLayer"),
                param("2. Satellite snow raster (class 4 = snow)", "snow", "GPRasterLayer"),
                param("3. Roads", "roads", "GPFeatureLayer", "Polyline"),
                param("4. Region", "region", "GPFeatureLayer", "Polygon"),
                param("Save flagged roads as", "flagged", "DEFeatureClass", direction="Output"),
                param("Avalanche paths", "paths", "DEFeatureClass", need="Derived", direction="Output")]

    def updateParameters(self, p):
        if not p[4].altered:
            p[4].value = os.path.join(arcpy.env.workspace or arcpy.env.scratchGDB, "Avalanche_Flagged_Roads")

    def execute(self, p, messages):
        dem, snow = (arcpy.Raster(arcpy.Describe(q.valueAsText).catalogPath) for q in p[:2])
        roads, region, out = (q.valueAsText for q in p[2:5])
        out_paths = "_Paths".join(os.path.splitext(out))
        sr, cw, ch = dem.spatialReference, dem.meanCellWidth, dem.meanCellHeight
        left, top = dem.extent.XMin, dem.extent.YMax

        if sr.type != "Projected" or abs(sr.metersPerUnit - 1) > 1e-6 or not 9 <= cw <= 31:
            stop("The DEM must be in a projected coordinate system in metres, with 10-30 m cells.")
        if snow.spatialReference.name in ("", "Unknown"):
            stop("The snow raster has no coordinate system. Run Define Projection on it first.")

        arcpy.env.overwriteOutput = True
        arcpy.env.outputCoordinateSystem = sr
        arcpy.env.outputZFlag = arcpy.env.outputMFlag = "Disabled"
        for name in ("extent", "mask", "cellSize", "snapRaster"):
            arcpy.ClearEnvironment(name)

        # 1. Roads inside the region, as DEM cells
        clipped, dense = r"memory\avy_roads", r"memory\avy_dense"
        path_area, hit_area = r"memory\avy_paths", r"memory\avy_hits"
        temp = os.path.join(arcpy.env.scratchGDB, "avy_temp")
        arcpy.analysis.PairwiseClip(roads, region, clipped)
        if int(arcpy.management.GetCount(clipped)[0]) == 0:
            stop("No roads fall inside the region.")
        arcpy.management.CopyFeatures(clipped, dense)
        arcpy.edit.Densify(dense, "DISTANCE", f"{cw / 2} Meters")
        xy = arcpy.da.FeatureClassToNumPyArray(dense, ["SHAPE@X", "SHAPE@Y"], explode_to_points=True)
        cells = np.column_stack(((top - xy["SHAPE@Y"]) // ch, (xy["SHAPE@X"] - left) // cw)).astype(int)
        size = np.array([dem.height, dem.width])
        inside = ((cells >= 0) & (cells < size)).all(1)
        if not inside.any():
            stop("The DEM does not cover any roads in the region.")
        if not inside.all():
            arcpy.AddWarning(f"{(~inside).mean():.0%} of the roads lie outside the DEM and were skipped.")
        cells = np.unique(cells[inside], axis=0)

        # 2 and 3. Simulate avalanches, one block of road at a time
        margin = int(np.ceil(SEARCH_DISTANCE / cw))
        first = np.maximum(cells.min(0) - margin, 0)
        last = np.minimum(cells.max(0) + margin + 1, size)
        paths, hits = np.zeros(last - first, "u1"), np.zeros(last - first, "u1")
        block = cells // int(BLOCK / cw)
        blocks = np.unique(block, axis=0)
        any_snow = False
        arcpy.SetProgressor("step", "Simulating avalanches...", 0, len(blocks))
        for b in blocks:
            here = cells[(block == b).all(1)]
            r0, c0 = np.maximum(here.min(0) - margin, 0)
            r1, c1 = np.minimum(here.max(0) + margin + 1, size)
            z = read(dem, r0, r1, c0, c1).astype("f4")
            z[(z < -500) | (z > 9000)] = np.nan                       # NoData

            k = max(1, round(250 / cw))      # snow pixels are 1-4 km, so one look-up per 250 m will do
            x, y = np.meshgrid(left + (np.arange(c0, c1, k) + k / 2) * cw,
                               top - (np.arange(r0, r1, k) + k / 2) * ch)
            s = snow_at(snow, sr, x, y)
            any_snow |= s.any()
            s = s.repeat(k, 0).repeat(k, 1)[:r1 - r0, :c1 - c0]

            road = np.zeros(z.shape, bool)
            road[tuple((here - (r0, c0)).T)] = True
            target = ndimage.binary_dilation(road, np.ones((3, 3)))   # one cell of slack around the road
            with np.errstate(all="ignore"):
                start, prime = start_zones(z, s, cw, ch)
                # For speed, skip slopes too far away to reach the road even in a straight line
                away = ndimage.distance_transform_edt(~target, (ch, cw))
                near = away * tan(MEDIUM_RUNOUT) < z - np.nanmin(z[target])
                found = avalanche_paths(z, cw, ch, start & near, prime & near, target)

            # Road cells touched by a path, then widened so the road line falls inside
            hit = ndimage.grey_dilation(ndimage.grey_dilation(found, (3, 3)) * road, (3, 3))
            window = np.s_[r0 - first[0]:r1 - first[0], c0 - first[1]:c1 - first[1]]
            np.maximum(paths[window], found, out=paths[window])
            np.maximum(hits[window], hit, out=hits[window])
            arcpy.SetProgressorPosition()

        if not any_snow:
            arcpy.AddWarning(f"The snow raster has no class {SNOW_CLASS} cells near these roads, so nothing can be flagged.")
        if not hits.any():
            arcpy.AddWarning("No road segments were flagged.")
            arcpy.management.CreateFeatureclass(*os.path.split(out), "POLYLINE", clipped, spatial_reference=sr)
            return

        # 4. Save the avalanche paths, and cut out the flagged road segments
        corner = arcpy.Point(left + first[1] * cw, top - last[0] * ch)
        for grid, polygons in ((paths, path_area), (hits, hit_area)):
            arcpy.NumPyArrayToRaster(grid, corner, cw, ch, 0).save(temp)
            arcpy.management.DefineProjection(temp, sr)
            arcpy.conversion.RasterToPolygon(temp, polygons, "NO_SIMPLIFY", "VALUE")
            arcpy.management.CalculateField(polygons, FIELD, "'High' if !gridcode! == 2 else 'Medium'",
                                            "PYTHON3", field_type="TEXT")
            arcpy.management.DeleteField(polygons, ["Id", "gridcode"])
            arcpy.management.Delete(temp)
        arcpy.management.CopyFeatures(path_area, out_paths)
        arcpy.analysis.PairwiseIntersect([clipped, hit_area], out, "NO_FID")
        arcpy.SetParameterAsText(5, out_paths)

        km = {"High": 0, "Medium": 0}
        field = arcpy.ListFields(out, FIELD[:10] + "*")[0].name      # shapefiles cut names to 10 letters
        with arcpy.da.SearchCursor(out, [field, "SHAPE@LENGTH"]) as rows:
            for level, metres in rows:
                km[level] += metres / 1000
        arcpy.AddMessage(f"Flagged roads: {km['High']:.1f} km High, {km['Medium']:.1f} km Medium")
        for item in (clipped, dense, path_area, hit_area):
            arcpy.management.Delete(item)

    def postExecute(self, p):
        """Colour the results on the map: High = red, Medium = orange."""
        try:
            view = arcpy.mp.ArcGISProject("CURRENT").activeMap
            out = p[4].valueAsText
            for path, opacity in ((out, 100), ("_Paths".join(os.path.splitext(out)), 45)):
                for layer in view.listLayers(os.path.splitext(os.path.basename(path))[0]):
                    look = layer.symbology
                    look.updateRenderer("UniqueValueRenderer")
                    look.renderer.fields = [FIELD]
                    for group in look.renderer.groups:
                        for item in group.items:
                            rgb = [215, 25, 28] if item.values[0][0] == "High" else [253, 141, 20]
                            item.symbol.color = {"RGB": rgb + [opacity]}
                            if opacity == 100:
                                item.symbol.size = 3
                            else:
                                item.symbol.outlineWidth = 0
                    layer.symbology = look
        except Exception:
            pass          # colours are a convenience; never fail the run over them
