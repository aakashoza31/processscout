import sand3d as s3d
import math

LEAF_THICKNESS = 20.0
LEAF_HEIGHT = 60.0
PIN_DIAMETER = 6.0
WALL_THICKNESS = 3.0
SHOULDER_LENGTH = 15.0
SHOULDER_ANGLE_DEG = 30.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_SPACING = 30.0
MOUNTING_HOLE_COUNT = 3
CHAMFER_SIZE = 0.5

inner_radius = PIN_DIAMETER / 2 + WALL_THICKNESS
outer_radius = LEAF_THICKNESS
shoulder_extension = SHOULDER_LENGTH / math.tan(math.radians(SHOULDER_ANGLE_DEG))
leaf = s3d.revolve("revolved_leaf", [(inner_radius, 0), (inner_radius, LEAF_HEIGHT - SHOULDER_LENGTH), (outer_radius, LEAF_HEIGHT - SHOULDER_LENGTH), (outer_radius + shoulder_extension, LEAF_HEIGHT), (inner_radius + shoulder_extension, LEAF_HEIGHT)])
s3d.chamfer(leaf, CHAMFER_SIZE, edges="all", angle=20.0)