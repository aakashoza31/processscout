import sand3d as s3d
import math

OUTER_BOTTOM_RADIUS = 12.0
HEIGHT = 70.0
DRAFT_ANGLE = 8.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 40.0
RIB_WIDTH = 5.0
CHAMFER_DIST = 1.0

outer_top_radius = OUTER_BOTTOM_RADIUS + HEIGHT * math.tan(math.radians(DRAFT_ANGLE))
inner_bottom_radius = OUTER_BOTTOM_RADIUS - WALL_THICKNESS
inner_top_radius = outer_top_radius - WALL_THICKNESS
rib_outer_radius = inner_bottom_radius + RIB_WIDTH
inner_slope = (inner_top_radius - inner_bottom_radius) / HEIGHT
rib_intersection_height = (rib_outer_radius - inner_bottom_radius) / inner_slope
outer_slope = (outer_top_radius - OUTER_BOTTOM_RADIUS) / HEIGHT
bevel_start_z = HEIGHT - CHAMFER_DIST
bevel_start_radius = OUTER_BOTTOM_RADIUS + outer_slope * bevel_start_z
bevel_top_radius = outer_top_radius - CHAMFER_DIST

shell = s3d.revolve("RevolvedShell", [
    (inner_bottom_radius, 0.0),
    (OUTER_BOTTOM_RADIUS, 0.0),
    (bevel_start_radius, bevel_start_z),
    (bevel_top_radius, HEIGHT),
    (inner_top_radius, HEIGHT),
    (inner_bottom_radius + inner_slope * rib_intersection_height, rib_intersection_height),
    (inner_bottom_radius, rib_intersection_height),
])