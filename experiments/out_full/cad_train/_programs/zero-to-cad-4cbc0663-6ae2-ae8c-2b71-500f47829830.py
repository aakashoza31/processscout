import sand3d as s3d

BLOCK_WIDTH = 70.0
BLOCK_LENGTH = 90.0
BLOCK_HEIGHT = 30.0
GROOVE_WIDTH = 55.0
GROOVE_DEPTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
NUM_HOLES = 4
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = BLOCK_WIDTH * 0.2
RIB_LENGTH = BLOCK_LENGTH * 0.9
RIB_HEIGHT = BLOCK_HEIGHT * 0.4

base = s3d.box("Block", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
# Groove enters the +Y face, centred across height and width.
groove = s3d.box("Groove tool", GROOVE_WIDTH, GROOVE_DEPTH + CHAMFER_SIZE * 2, GROOVE_DEPTH)
groove = s3d.at(groove, y=BLOCK_LENGTH / 2 - GROOVE_DEPTH / 2 + CHAMFER_SIZE, z=BLOCK_HEIGHT / 2 - GROOVE_DEPTH / 2)
s3d.cut(base, groove)
# Side-drilled holes originate on the inner pocket plane and continue through the rear face.
side_holes = s3d.cylinder("Side hole tool", HOLE_DIAMETER, BLOCK_LENGTH + GROOVE_DEPTH)
side_holes = s3d.at(side_holes, rx=90, y=(BLOCK_LENGTH / 2 - GROOVE_DEPTH / 2) - (BLOCK_LENGTH + GROOVE_DEPTH) / 2, z=BLOCK_HEIGHT / 2)
s3d.cut(base, s3d.at(side_holes, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING)))
# Four vertical mounting holes.
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT + CHAMFER_SIZE * 2, on=s3d.grid(2, 2, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET))