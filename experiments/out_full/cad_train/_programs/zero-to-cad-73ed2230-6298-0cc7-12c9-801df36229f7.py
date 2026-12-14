import sand3d as s3d
import math

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 10.0
THROUGH_HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 90.0
CHAMFER_SIZE = 1.5
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_EDGE_MARGIN = 10.0

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
rib_offset_y = BLOCK_WIDTH / 2 - CHAMFER_SIZE - RIB_THICKNESS / 2

def rib(y):
    piece = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, BLOCK_LENGTH), RIB_HEIGHT), y=y)
    return s3d.chamfer(piece, CHAMFER_SIZE, edges="bottom")

s3d.join(base, rib(rib_offset_y), rib(-rib_offset_y))
countersink_depth = (COUNTERSINK_DIAMETER - THROUGH_HOLE_DIAMETER) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
s3d.hole(base, THROUGH_HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
mount_y = BLOCK_WIDTH / 2 - MOUNT_HOLE_EDGE_MARGIN
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, 2 * mount_y))