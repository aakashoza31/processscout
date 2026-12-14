import sand3d as s3d
import math

BODY_WIDTH = 60.0
BODY_DEPTH = 30.0
BODY_HEIGHT = 10.0
CHAMFER_DISTANCE = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_COUNT = 4
HOLE_DEPTH = 6.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 5.0

half_w = BODY_WIDTH / 2
half_d = BODY_DEPTH / 2
front_left_x = half_w - NOTCH_WIDTH
front_y = half_d
rear_left_y = half_d - NOTCH_HEIGHT
slanted_edge_length = math.sqrt((front_left_x + half_w) ** 2 + (front_y - rear_left_y) ** 2)
slant_chamfer_dx = CHAMFER_DISTANCE * (front_left_x + half_w) / slanted_edge_length
slant_chamfer_dy = CHAMFER_DISTANCE * (front_y - rear_left_y) / slanted_edge_length

body = s3d.extrude("body", s3d.poly([
    (-half_w, -half_d),
    (half_w, -half_d),
    (half_w, front_y - CHAMFER_DISTANCE),
    (half_w - CHAMFER_DISTANCE, front_y),
    (front_left_x + CHAMFER_DISTANCE, front_y),
    (front_left_x - slant_chamfer_dx, front_y - slant_chamfer_dy),
    (-half_w, rear_left_y),
]), BODY_HEIGHT)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH,
         on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))