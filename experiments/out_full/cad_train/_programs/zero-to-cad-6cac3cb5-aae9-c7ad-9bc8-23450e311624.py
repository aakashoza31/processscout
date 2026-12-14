import sand3d as s3d
import math

BASE_DIAMETER = 30.0
BASE_THICKNESS = 5.0
LEAF_LENGTH = 20.0
LEAF_WIDTH = 10.0
LEAF_THICKNESS = 2.5
LEAF_CURVATURE_RADIUS = 5.0
LEAF_GAP = 2.0
LEAF_INSET = 1.0
LEAF_OVERLAP = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
CHAMFER_SIZE = 0.6

leaf_start_x = BASE_DIAMETER / 2 - LEAF_INSET
leaf_end_x = leaf_start_x + LEAF_LENGTH - LEAF_GAP
leaf_tip_x = leaf_start_x + LEAF_LENGTH
arc_center_x = (leaf_end_x**2 + (LEAF_WIDTH / 2)**2 - leaf_tip_x**2) / (2 * (leaf_end_x - leaf_tip_x))
arc_radius = math.sqrt((leaf_end_x - arc_center_x)**2 + (LEAF_WIDTH / 2)**2)
arc_angle = math.degrees(math.atan2(LEAF_WIDTH / 2, leaf_end_x - arc_center_x))
base = s3d.extrude("Base", s3d.circle(BASE_DIAMETER), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
leaf_profile = s3d.poly([(leaf_start_x, -LEAF_WIDTH / 2), (leaf_end_x, -LEAF_WIDTH / 2), s3d.arc(center=(arc_center_x, 0), r=arc_radius, start=-arc_angle, end=arc_angle), (leaf_start_x, LEAF_WIDTH / 2)])
leaf = s3d.at(s3d.extrude("Leaf", leaf_profile, LEAF_THICKNESS), z=BASE_THICKNESS - LEAF_OVERLAP)
other_leaf = s3d.transform(s3d.copy(leaf), mirror="x")
s3d.join(base, leaf, other_leaf)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING), depth=BASE_THICKNESS + LEAF_THICKNESS + 2 * LEAF_OVERLAP + 2.0)
