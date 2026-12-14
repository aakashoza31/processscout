import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_HEIGHT = 20.0
THICKNESS_START = 4.0
THICKNESS_END = 8.0
PIN_HOLE_DIAMETER = 5.0
PIN_SPACING = 12.0
EDGE_CHAMFER = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 4.0

leaf = s3d.loft("Leaf",
    s3d.at(s3d.rect(LEAF_WIDTH, LEAF_LENGTH), z=0),
    s3d.at(s3d.rect(LEAF_WIDTH * THICKNESS_END / THICKNESS_START, LEAF_LENGTH * THICKNESS_END / THICKNESS_START), z=LEAF_HEIGHT))
s3d.chamfer(leaf, EDGE_CHAMFER * 1.5, angle=30)
s3d.hole(leaf, PIN_HOLE_DIAMETER, on=s3d.grid(2, 2, PIN_SPACING, PIN_SPACING), depth=LEAF_HEIGHT + EDGE_CHAMFER * 2)
s3d.pocket(leaf, s3d.rect(LEAF_WIDTH - 2 * EDGE_CHAMFER, LEAF_LENGTH - 2 * EDGE_CHAMFER), depth=RIB_HEIGHT, on=leaf.face("end"))
side_cuts = s3d.at(s3d.box("side rib cutter", RIB_HEIGHT + EDGE_CHAMFER, RIB_WIDTH, LEAF_LENGTH - 2 * EDGE_CHAMFER), x=3.5, y=-5, z=-(LEAF_LENGTH - 2 * EDGE_CHAMFER) / 2 + LEAF_HEIGHT / 2)
side_cut_2 = s3d.copy(side_cuts)
s3d.at(side_cut_2, y=5)
s3d.cut(leaf, side_cuts, side_cut_2)