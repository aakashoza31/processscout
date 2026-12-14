import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_HEIGHT = 30.0
DRAFT_ANGLE_DEG = 10.0
DRAFT_HEIGHT = 20.0
WALL_THICKNESS = 3.0
RIB_WIDTH = 3.0
RIB_THICKNESS = 2.0
RIB_CLEARANCE = 0.5
RIB_COUNT = 6
RIB_BASE_OFFSET = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0

slope = math.tan(math.radians(DRAFT_ANGLE_DEG))
top_height = BASE_HEIGHT + DRAFT_HEIGHT
top_radius = BASE_RADIUS + DRAFT_HEIGHT * slope
inner_radius = BASE_RADIUS - WALL_THICKNESS
wall_offset = WALL_THICKNESS * math.sqrt(1.0 + slope * slope)
inner_bottom_z = WALL_THICKNESS
inner_top_z = top_height - WALL_THICKNESS
inner_join_z = BASE_HEIGHT + (inner_radius - BASE_RADIUS + wall_offset) / slope
inner_top_radius = BASE_RADIUS + (inner_top_z - BASE_HEIGHT) * slope - wall_offset

outer = s3d.revolve("outer", [(0, 0), (BASE_RADIUS, 0), (BASE_RADIUS, BASE_HEIGHT), (top_radius, top_height), (0, top_height)])
cavity = s3d.revolve("cavity", [(0, inner_bottom_z), (inner_radius, inner_bottom_z), (inner_radius, inner_join_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(outer, cavity)

rib_height = top_height - 5.0
rib_center_x = inner_radius - RIB_CLEARANCE - RIB_THICKNESS / 2.0
rib = s3d.box("rib", RIB_WIDTH, rib_height, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_x), z=RIB_BASE_OFFSET)
s3d.join(outer, ribs)

s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING), depth=top_height)
s3d.chamfer(outer, CHAMFER_DIST, angle=30)
