import sand3d as s3d
import math

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
KNUCKLE_RADIUS = 10.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
HOLE_SPACING = (LEAF_LENGTH - 2 * LEAF_THICKNESS) / (HOLE_COUNT - 1)
CHAMFER_ANGLE = 25.0
CHAMFER_DISTANCE = LEAF_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))

leaf = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.hole(leaf, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-LEAF_LENGTH / 2 + LEAF_THICKNESS))
notch = s3d.cylinder("Knuckle notch", 2 * KNUCKLE_RADIUS, 2 * LEAF_THICKNESS)
notch = s3d.at(notch, x=-LEAF_LENGTH / 2 + LEAF_THICKNESS / 2, y=0, z=LEAF_THICKNESS / 2, ry=90)
s3d.cut(leaf, notch)
s3d.chamfer(leaf, CHAMFER_DISTANCE, edges="side")