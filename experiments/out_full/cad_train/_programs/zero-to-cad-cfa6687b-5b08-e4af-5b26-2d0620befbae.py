import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
TIP_RADIUS = 8.0
PIN_SEAT_DIAMETER = 10.0
PIN_SEAT_DEPTH = 4.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
GROOVE_MARGIN = 4.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
RIB_MARGIN = 5.0

BASE_LENGTH = LEAF_LENGTH - TIP_RADIUS
RIB_LENGTH = LEAF_WIDTH - 2 * RIB_MARGIN

leaf = s3d.box("leaf", BASE_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
tip = s3d.at(s3d.cylinder("tip", 2 * TIP_RADIUS, LEAF_THICKNESS), x=BASE_LENGTH / 2)
leaf = s3d.join(leaf, tip)
s3d.chamfer(leaf, CHAMFER_SIZE, edges="bottom")
s3d.hole(leaf, PIN_SEAT_DIAMETER, depth=PIN_SEAT_DEPTH)
groove_cutter_depth = GROOVE_DEPTH + 2 * CHAMFER_SIZE
groove = s3d.at(s3d.box("groove cutter", groove_cutter_depth, GROOVE_WIDTH, LEAF_WIDTH - 2 * GROOVE_MARGIN), x=BASE_LENGTH / 2 + TIP_RADIUS - GROOVE_DEPTH + groove_cutter_depth / 2 - CHAMFER_SIZE, z=LEAF_THICKNESS / 2)
s3d.cut(leaf, groove)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING).move(x=0), z=-RIB_HEIGHT)
s3d.join(leaf, ribs)