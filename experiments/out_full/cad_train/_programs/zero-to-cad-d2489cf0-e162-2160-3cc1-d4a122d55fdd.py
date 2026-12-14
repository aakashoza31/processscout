import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 15.0
PIN_DIAMETER = 6.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
CHAMFER_DIST = 1.0

leaf = s3d.box("base_leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.cut(leaf,
        s3d.at(s3d.box("slot_cutter", SLOT_WIDTH, SLOT_HEIGHT, 2 * LEAF_THICKNESS), z=-LEAF_THICKNESS / 2),
        s3d.at(s3d.cylinder("pin_cutter", PIN_DIAMETER, 2 * LEAF_THICKNESS), z=-LEAF_THICKNESS / 2))
rib_center_x = LEAF_LENGTH / 2 - RIB_WIDTH / 2 - 5
rib_length = LEAF_WIDTH - 10
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_center_x, z=-RIB_HEIGHT)
s3d.join(leaf, rib)
s3d.chamfer(leaf, CHAMFER_DIST, edges="top")