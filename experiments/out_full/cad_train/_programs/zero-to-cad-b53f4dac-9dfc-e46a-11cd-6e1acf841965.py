import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
SLOT_LENGTH = 22.0
SLOT_WIDTH = 6.0
SLOT_FILLET_RADIUS = 1.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 50.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 20.0
EDGE_CHAMFER = 0.5

leaf = s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, LEAF_WIDTH * 0.6, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=0)
s3d.join(leaf, ribs)
s3d.chamfer(leaf, EDGE_CHAMFER, angle=30)
s3d.hole(leaf, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, LEAF_WIDTH - 16))
s3d.hole(leaf, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=-(LEAF_WIDTH - 16) / 2))
s3d.pocket(leaf, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET_RADIUS), depth=LEAF_THICKNESS + RIB_HEIGHT + 2, on=leaf.face("top"))