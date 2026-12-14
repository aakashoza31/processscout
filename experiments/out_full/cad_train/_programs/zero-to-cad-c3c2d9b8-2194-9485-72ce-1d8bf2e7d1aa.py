import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 5.0
BEARING_SEAT_DIAMETER = 30.0
BEARING_SEAT_DEPTH = 10.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_SPACING = 15.0
FILLET_RADIUS = 0.5

block = s3d.box("Parametric block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(block, CHAMFER_SIZE)
s3d.hole(block, BEARING_SEAT_DIAMETER, depth=BEARING_SEAT_DEPTH, on=block.face("top"))
hole_offset = BLOCK_LENGTH / 2 - WALL_THICKNESS - MOUNT_HOLE_SPACING / 2
side_frames = [s3d.Frame((x, 0, BLOCK_HEIGHT / 2), normal=(0, 1, 0)) for x in (-hole_offset, hole_offset)]
s3d.hole(block, MOUNT_HOLE_DIAMETER, on=side_frames)
