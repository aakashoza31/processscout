import sand3d as s3d
import math

BLOCK_WIDTH = 80.0
BLOCK_LENGTH = 60.0
BLOCK_HEIGHT = 20.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 45.0
POCKET_DEPTH = 12.0
CSK_DIAMETER = 8.0
CSK_ANGLE = 82.0
THROUGH_HOLE_DIA = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 40.0
EDGE_CHAMFER = 1.5
EDGE_FILLET = 2.0
CORNER_FILLET = 4.0

base = s3d.extrude("base", s3d.rect(BLOCK_WIDTH, BLOCK_LENGTH), BLOCK_HEIGHT)
s3d.fillet(base, CORNER_FILLET, edges="all")
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, BLOCK_LENGTH), RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, rib)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_LENGTH), y=BLOCK_LENGTH / 2 - POCKET_DEPTH / 2, z=BLOCK_HEIGHT / 2 + BLOCK_HEIGHT / 2 - POCKET_LENGTH / 2)
s3d.cut(base, pocket)
s3d.hole(base, THROUGH_HOLE_DIA, csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.hole(base, THROUGH_HOLE_DIA, on=(RIB_WIDTH / 2 + 10, 0))
mount_tool = s3d.cylinder("mount hole cutter", MOUNT_HOLE_DIA, BLOCK_WIDTH + 2)
for_mount = s3d.at(mount_tool, x=-(BLOCK_WIDTH + 2) / 2, y=-MOUNT_SPACING / 2, z=BLOCK_HEIGHT / 2, ry=90)
for_other_mount = s3d.at(s3d.copy(mount_tool), x=-(BLOCK_WIDTH + 2) / 2, y=MOUNT_SPACING / 2, z=BLOCK_HEIGHT / 2, ry=90)
s3d.cut(base, for_mount, for_other_mount)