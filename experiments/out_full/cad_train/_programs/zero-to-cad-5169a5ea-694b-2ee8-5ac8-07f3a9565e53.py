import sand3d as s3d
import math

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 3.0
LEAF_LENGTH = 50.0
LEAF_WIDTH = 15.0
LEAF_THICKNESS = 4.0
TIP_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
CHAMFER_DISTANCE = 2.0

half_width = LEAF_WIDTH / 2
leaf_start_y = -BASE_DEPTH / 2
leaf_end_y = leaf_start_y + LEAF_LENGTH
tip_y = leaf_end_y - TIP_FILLET_RADIUS
arc_center_y = (half_width ** 2 + tip_y ** 2 - leaf_end_y ** 2) / (2 * (tip_y - leaf_end_y))
arc_radius = leaf_end_y - arc_center_y
arc_angle = math.degrees(math.atan2(tip_y - arc_center_y, half_width))
base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
leaf = s3d.extrude("Leaf", s3d.poly([
    (-half_width, leaf_start_y),
    (half_width, leaf_start_y),
    (half_width, tip_y),
    s3d.arc(center=(0, arc_center_y), r=arc_radius, start=arc_angle, end=180 - arc_angle),
]), LEAF_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.hole(leaf, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, leaf_start_y + LEAF_LENGTH - TIP_FILLET_RADIUS - HOLE_DEPTH / 2))