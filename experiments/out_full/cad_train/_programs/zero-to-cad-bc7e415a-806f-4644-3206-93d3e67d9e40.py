import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 2.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_OFFSET = 10.0
TEAR_DROP_LENGTH = 20.0
TEAR_DROP_WIDTH = 10.0
TEAR_OFFSET = 25.0
MOUNT_FILLET = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_EDGE_OFFSET = 5.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_OFFSET = 12.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 3.0

leaf = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
pocket_center_x = -LEAF_LENGTH / 2 + POCKET_OFFSET + POCKET_LENGTH / 2
tear_center_x = -LEAF_LENGTH / 2 + TEAR_OFFSET + TEAR_DROP_LENGTH / 2
rib_center_x = -LEAF_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
tab_center_x = -LEAF_LENGTH / 2 + MOUNT_EDGE_OFFSET + TAB_THICKNESS / 2
side_hole = s3d.Frame((0, -LEAF_LENGTH / 2 + MOUNT_EDGE_OFFSET + MOUNT_HOLE_SPACING / 2, 0), normal=(1, 0, 0))
s3d.hole(leaf, MOUNT_HOLE_DIA, depth=LEAF_LENGTH + 2 * CHAMFER_SIZE, on=side_hole)
s3d.cut(leaf, s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), LEAF_THICKNESS + 2 * CHAMFER_SIZE), x=pocket_center_x, z=-CHAMFER_SIZE))
s3d.cut(leaf, s3d.at(s3d.extrude("Slot cutter", s3d.slot(TEAR_DROP_LENGTH, TEAR_DROP_WIDTH), LEAF_THICKNESS + 2 * CHAMFER_SIZE), x=tear_center_x, z=-CHAMFER_SIZE))
s3d.chamfer(leaf, CHAMFER_SIZE, edges="top")
s3d.cut(leaf, s3d.at(s3d.extrude("Rib cutter", s3d.rect(RIB_WIDTH, RIB_LENGTH), LEAF_THICKNESS + 2 * CHAMFER_SIZE), x=rib_center_x, z=-CHAMFER_SIZE))
tab = s3d.at(s3d.box("Tab", TAB_THICKNESS, LEAF_WIDTH, TAB_HEIGHT), x=tab_center_x)
s3d.join(leaf, tab)