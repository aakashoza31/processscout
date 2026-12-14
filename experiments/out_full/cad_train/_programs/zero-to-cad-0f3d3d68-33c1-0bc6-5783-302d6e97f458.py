import sand3d as s3d

LEAF_LENGTH = 60.0
LEAF_THICKNESS = 8.0
LEAF_RADIUS = 30.0
POCKET_DEPTH = 4.0
POCKET_WIDTH = 12.0
POCKET_MARGIN = 10.0
PIN_HOLE_DIAMETER = 3.0
CHAMFER_SIZE = 1.0

leaf = s3d.revolve("Leaf", [(22, 0), (30, 0), (30, 59), (29, 60), (23, 60), (22, 59)])
pocket_length = LEAF_LENGTH - 2 * POCKET_MARGIN
cutter = s3d.box("PocketCutter", POCKET_DEPTH, POCKET_WIDTH, pocket_length)
cutter = s3d.at(cutter, x=28, y=-POCKET_WIDTH/2, z=POCKET_MARGIN)
s3d.cut(leaf, cutter)
pin = s3d.cylinder("PinCutter", PIN_HOLE_DIAMETER, POCKET_WIDTH)
pin = s3d.at(pin, x=26, z=LEAF_LENGTH/2, rx=90)
s3d.cut(leaf, pin)
