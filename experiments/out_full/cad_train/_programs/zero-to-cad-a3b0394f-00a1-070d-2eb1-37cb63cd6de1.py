import sand3d as s3d
import math

CAP_HEIGHT = 50.0
BOTTOM_DIAMETER = 80.0
TOP_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 15.0
HOLE_OFFSET_RADIUS = 20.0
CHAMFER_SIZE = 2.0
RIB_HEIGHT = 12.0
RIB_RADIUS_FACTOR = 0.3

bottom_radius = BOTTOM_DIAMETER / 2
top_radius = TOP_DIAMETER / 2
side_slope = (bottom_radius - top_radius) / CAP_HEIGHT
wall_normal_factor = math.sqrt(1 + side_slope * side_slope)
chamfer_vertical = CHAMFER_SIZE / wall_normal_factor
chamfer_radial = side_slope * chamfer_vertical
inner_bottom_z = WALL_THICKNESS
inner_top_z = CAP_HEIGHT - WALL_THICKNESS
inner_bottom_radius = bottom_radius - side_slope * inner_bottom_z - WALL_THICKNESS * wall_normal_factor
inner_top_radius = bottom_radius - side_slope * inner_top_z - WALL_THICKNESS * wall_normal_factor
cap = s3d.revolve("Cap", [(0, 0), (bottom_radius, 0), (bottom_radius-side_slope*(CAP_HEIGHT-chamfer_vertical), CAP_HEIGHT-chamfer_vertical), (top_radius-CHAMFER_SIZE, CAP_HEIGHT), (0, CAP_HEIGHT)])
cavity = s3d.revolve("Cavity", [(0, inner_bottom_z), (inner_bottom_radius, inner_bottom_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(cap, cavity)
s3d.hole(cap, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(3, HOLE_OFFSET_RADIUS).move(z=CAP_HEIGHT))