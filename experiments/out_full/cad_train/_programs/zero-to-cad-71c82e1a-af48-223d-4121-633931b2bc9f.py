import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 15.0
BLOCK_TAPER = 2.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0
POCKET_FILLET = 1.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_EDGE = 8.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT, taper=BLOCK_TAPER)
base = s3d.chamfer(base, CHAMFER_SIZE, angle=BLOCK_TAPER)
pocket_profile = s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=POCKET_FILLET)
s3d.pocket(base, pocket_profile, depth=POCKET_DEPTH, on=base.face("top"))
px = BLOCK_LENGTH / 2 - MOUNT_HOLE_EDGE - MOUNT_HOLE_DIAMETER / 2
py = BLOCK_WIDTH / 2 - MOUNT_HOLE_EDGE - MOUNT_HOLE_DIAMETER / 2
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * px, 2 * py))