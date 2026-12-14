import sand3d as s3d
import math

BASE_DIAMETER = 80.0
TOP_DIAMETER = 40.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
INNER_HOLE_DIAMETER = 20.0
CHAMFER_SIZE = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = 4.0
TAB_COUNT = 6

base_radius = BASE_DIAMETER / 2
top_radius = TOP_DIAMETER / 2
radius_slope = (base_radius - top_radius) / CAP_HEIGHT
offset_scale = math.sqrt(1 + radius_slope * radius_slope)
inner_radius_offset = WALL_THICKNESS * offset_scale
inner_z_offset = WALL_THICKNESS * radius_slope / offset_scale
inner_bottom_z = WALL_THICKNESS
inner_top_z = CAP_HEIGHT - WALL_THICKNESS
inner_bottom_radius = base_radius - radius_slope * (inner_bottom_z + inner_z_offset) - inner_radius_offset
inner_top_radius = base_radius - radius_slope * (inner_top_z + inner_z_offset) - inner_radius_offset

cap = s3d.revolve("Cap", [(0, 0), (base_radius, 0), (top_radius, CAP_HEIGHT), (0, CAP_HEIGHT)])
cavity = s3d.revolve("Cavity", [(0, inner_bottom_z), (inner_bottom_radius, inner_bottom_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(cap, cavity)
s3d.hole(cap, INNER_HOLE_DIAMETER, on=cap.face("top"))
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")
tab_radius = base_radius - WALL_THICKNESS - TAB_THICKNESS / 2
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), on=s3d.ring(TAB_COUNT, tab_radius), z=-TAB_THICKNESS)
s3d.join(cap, tabs)
