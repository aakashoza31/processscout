import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 8.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 2.0
CAVITY_WIDTH = 20.0
CAVITY_HEIGHT = 10.0
CAVITY_DEPTH = 6.0
CHAMFER_DIST = 1.0
RIB_OFFSET = 5.0
CAVITY_OFFSET = 5.0

rib_center_x = -LEAF_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
cavity_center_x = LEAF_LENGTH / 2 - CAVITY_OFFSET - CAVITY_WIDTH / 2
leaf = s3d.chamfer(s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS), CHAMFER_DIST)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=rib_center_x, z=-RIB_HEIGHT)
s3d.join(leaf, rib)
s3d.pocket(leaf, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=leaf.face("top").move(x=cavity_center_x))