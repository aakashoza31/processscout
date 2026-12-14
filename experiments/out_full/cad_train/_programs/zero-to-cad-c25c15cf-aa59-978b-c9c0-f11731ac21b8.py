import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
KNUCKLE_RADIUS = 6.0
KNUCKLE_LENGTH = 8.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 0.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 2.0

plate = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_DIST), LEAF_THICKNESS)
knuckle_height = KNUCKLE_LENGTH - POCKET_DEPTH
knuckle = s3d.at(s3d.cylinder("Knuckle", 2 * KNUCKLE_RADIUS, knuckle_height), z=LEAF_THICKNESS)
leaf = s3d.join(plate, knuckle)
s3d.fillet(leaf, FILLET_RADIUS, edges="top")