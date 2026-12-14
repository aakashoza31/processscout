import sand3d as s3d
import math

OUTER_RADIUS_BOTTOM = 45.0
OUTER_RADIUS_TOP = 30.0
CAP_HEIGHT = 60.0
WALL_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
POCKET_OUTER_RADIUS = 20.0
POCKET_INNER_RADIUS = 15.0
POCKET_DEPTH = 12.0
SIDE_HOLE_DIAMETER = 8.0
SIDE_HOLE_OFFSET = 25.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
RIB_COUNT = 6

slope = (OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / CAP_HEIGHT
offset_radial = WALL_THICKNESS * math.sqrt(1.0 + slope * slope)
offset_vertical = WALL_THICKNESS * slope / math.sqrt(1.0 + slope * slope)
inner_bottom_z = WALL_THICKNESS + offset_vertical
inner_top_z = CAP_HEIGHT - WALL_THICKNESS - offset_vertical
inner_bottom_radius = OUTER_RADIUS_BOTTOM - slope * inner_bottom_z - offset_radial
inner_top_radius = OUTER_RADIUS_BOTTOM - slope * inner_top_z - offset_radial

cap = s3d.revolve("cap", [(0, 0), (OUTER_RADIUS_BOTTOM - CHAMFER_SIZE, 0), (OUTER_RADIUS_BOTTOM, CHAMFER_SIZE), (OUTER_RADIUS_TOP, CAP_HEIGHT), (inner_top_radius, CAP_HEIGHT - WALL_THICKNESS), (inner_top_radius, inner_top_z), (inner_bottom_radius, inner_bottom_z), (inner_bottom_radius, WALL_THICKNESS), (0, WALL_THICKNESS)])
s3d.hole(cap, SIDE_HOLE_DIAMETER, on=(SIDE_HOLE_OFFSET, 0))
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_WIDTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS_BOTTOM - WALL_THICKNESS - RIB_THICKNESS / 2))
s3d.join(cap, ribs)