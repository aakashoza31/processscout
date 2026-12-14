import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 6.0
LIP_HEIGHT = 4.0
SHAFT_DIAMETER = 15.0
CHAMFER_SIZE = 1.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
chamfer_slant_offset = CHAMFER_SIZE / math.sqrt(2)
cap = s3d.revolve("Cap", [
    (outer_radius, 0),
    (outer_radius, CAP_HEIGHT - LIP_HEIGHT),
    (outer_radius - LIP_HEIGHT + chamfer_slant_offset, CAP_HEIGHT - chamfer_slant_offset),
    (outer_radius - LIP_HEIGHT - CHAMFER_SIZE, CAP_HEIGHT),
    (SHAFT_DIAMETER / 2, CAP_HEIGHT),
    (SHAFT_DIAMETER / 2, CAP_HEIGHT - LIP_HEIGHT),
    (inner_radius, CAP_HEIGHT - LIP_HEIGHT),
    (inner_radius, 0),
])