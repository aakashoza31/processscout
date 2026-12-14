import sand3d as s3d
import math

BASE_WIDTH = 60.0
TRI_HEIGHT = 35.0
DUCT_LENGTH = 80.0
WALL_THICKNESS = 1.0
HOLE_DIAMETER = 3.0
HOLE_COUNT_PER_EDGE = 5

half_base = BASE_WIDTH / 2
side_ratio = half_base / TRI_HEIGHT
normal_factor = math.sqrt(1 + side_ratio ** 2)
inner_bottom = -TRI_HEIGHT / 2 + WALL_THICKNESS
side_intercept = half_base - side_ratio * TRI_HEIGHT / 2
inner_side_x = side_intercept - side_ratio * inner_bottom - WALL_THICKNESS * normal_factor
inner_top = TRI_HEIGHT / 2 - WALL_THICKNESS * normal_factor / side_ratio
outer = s3d.extrude("TriangularDuct", s3d.poly([(-half_base, -TRI_HEIGHT / 2), (half_base, -TRI_HEIGHT / 2), (0, TRI_HEIGHT / 2)]), DUCT_LENGTH)
inner = s3d.extrude("InteriorCutter", s3d.poly([(-inner_side_x, inner_bottom), (inner_side_x, inner_bottom), (0, inner_top)]), DUCT_LENGTH - 2 * WALL_THICKNESS)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
edge_length = math.hypot(half_base, TRI_HEIGHT)
spacing = edge_length / (HOLE_COUNT_PER_EDGE + 1)
base_row = s3d.grid(HOLE_COUNT_PER_EDGE, 1, BASE_WIDTH / (HOLE_COUNT_PER_EDGE + 1)).move(y=-TRI_HEIGHT / 2)
right_row = s3d.grid(HOLE_COUNT_PER_EDGE, 1, spacing).move(x=BASE_WIDTH / 4).turn(rz=math.degrees(math.atan2(TRI_HEIGHT, -half_base)))
left_row = s3d.grid(HOLE_COUNT_PER_EDGE, 1, spacing).move(x=-BASE_WIDTH / 4).turn(rz=math.degrees(math.atan2(-TRI_HEIGHT, -half_base)))
s3d.hole(outer, HOLE_DIAMETER, on=base_row)
s3d.hole(outer, HOLE_DIAMETER, on=right_row)
s3d.hole(outer, HOLE_DIAMETER, on=left_row)