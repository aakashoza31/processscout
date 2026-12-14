import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_THICKNESS = 8.0
CUTOUT_LENGTH = 60.0
CUTOUT_WIDTH = 20.0
CUTOUT_DEPTH = BLOCK_THICKNESS + 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0
RIB_OFFSET = 10.0
MOUNT_HOLE_DIAMETER = 5.0
EDGE_CHAMFER = 1.0

base = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
tab = s3d.extrude("rib ends", s3d.rect(RIB_SPACING, RIB_THICKNESS), RIB_HEIGHT)
tabs = s3d.at(tab, x=-(BLOCK_LENGTH / 2 + RIB_SPACING / 2), z=0)
tabs2 = s3d.at(s3d.copy(tab), x=BLOCK_LENGTH / 2 + RIB_SPACING / 2, z=0)
s3d.join(base, tabs, tabs2)
s3d.chamfer(base, EDGE_CHAMFER, edges="all")