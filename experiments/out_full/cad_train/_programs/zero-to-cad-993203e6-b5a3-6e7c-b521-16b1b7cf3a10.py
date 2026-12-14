import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
SLOPE_DROP = 10.0
HOLE_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 15.0
CHAMFER_SIZE = 3.0
REAR_POCKET_OFFSET = 5.0
REAR_POCKET_WIDTH = 12.0

profile = s3d.poly([(-BLOCK_LENGTH/2, 0), (BLOCK_LENGTH/2, 0), (BLOCK_LENGTH/2, BLOCK_HEIGHT-SLOPE_DROP), (-BLOCK_LENGTH/2, BLOCK_HEIGHT)])
base = s3d.extrude("Part", profile, BLOCK_WIDTH, on=s3d.Frame((0, BLOCK_WIDTH/2, 0), normal=(0, -1, 0)))
length = math.sqrt(BLOCK_LENGTH**2 + SLOPE_DROP**2)
s3d.hole(base, HOLE_DIAMETER, on=s3d.Frame((0, 0, BLOCK_HEIGHT-SLOPE_DROP/2), normal=(-SLOPE_DROP/length, 0, -BLOCK_LENGTH/length)))
mount_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0), up=(0, 0, 1)) for x in [-BLOCK_LENGTH/4, BLOCK_LENGTH/4] for z in [BLOCK_HEIGHT/2-MOUNT_HOLE_SPACING/2, BLOCK_HEIGHT/2+MOUNT_HOLE_SPACING/2]]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mount_frames)