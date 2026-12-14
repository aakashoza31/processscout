import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 50.0
LEAF_THICKNESS = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 2.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_EDGE_CLEARANCE = 6.0
MOUNT_HOLE_SPACING = 40.0
TAB_LENGTH = 15.0
TAB_HEIGHT = 4.0
FILLET_RADIUS = 0.5

base = s3d.extrude("base", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, r=FILLET_RADIUS), LEAF_THICKNESS)
base = s3d.at(base, y=-2)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
rib = s3d.extrude("rib", s3d.rect(POCKET_LENGTH + 2 * RIB_WIDTH, POCKET_WIDTH + 2 * RIB_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
rib = s3d.at(rib, y=-2, z=LEAF_THICKNESS)
s3d.join(base, rib)
hole_x = LEAF_LENGTH / 2 - MOUNT_EDGE_CLEARANCE - MOUNT_HOLE_DIA / 2
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * hole_x).move(y=-2))
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, LEAF_THICKNESS), TAB_HEIGHT)
tab = s3d.at(tab, x=LEAF_LENGTH / 2 - TAB_LENGTH / 2, y=LEAF_WIDTH / 2 + LEAF_THICKNESS / 2 - 2, z=(LEAF_THICKNESS - TAB_HEIGHT) / 2)
s3d.join(base, tab)