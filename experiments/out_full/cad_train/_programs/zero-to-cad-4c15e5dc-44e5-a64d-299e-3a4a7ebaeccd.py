import sand3d as s3d
LEAF_LENGTH = 60.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
LEAF_GAP = 1.5
CENTRAL_HOLE_DIAMETER = 8.0
TIP_CHAMFER_DISTANCE = 1.0
BASE_WIDTH = 50.0
BASE_DEPTH = 20.0
BASE_HEIGHT = 5.0
BASE_CORNER_RADIUS = 2.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT)
base = s3d.at(base, x=-((LEAF_LENGTH - BASE_WIDTH) / 2))
leaf = s3d.extrude("Leaf", s3d.poly([(0, -LEAF_WIDTH / 2), (LEAF_LENGTH - 2, -LEAF_WIDTH / 2), (LEAF_LENGTH, 0), (LEAF_LENGTH - 2, LEAF_WIDTH / 2), (0, LEAF_WIDTH / 2)]), LEAF_THICKNESS)
leaf = s3d.at(leaf, x=-((LEAF_LENGTH - BASE_WIDTH) / 2), z=BASE_HEIGHT)
slot = s3d.at(s3d.box("Slot", LEAF_GAP, LEAF_WIDTH * 1.2, LEAF_THICKNESS + 0.01), x=LEAF_LENGTH / 2, z=LEAF_THICKNESS / 2)
s3d.cut(leaf, slot)
s3d.hole(leaf, CENTRAL_HOLE_DIAMETER, on=(LEAF_LENGTH / 2 - (LEAF_LENGTH - BASE_WIDTH) / 2, 0), depth=LEAF_THICKNESS)
s3d.chamfer(leaf, TIP_CHAMFER_DISTANCE, edges="side")
s3d.join(base, leaf)