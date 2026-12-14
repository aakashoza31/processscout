import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
PAD_DIAMETER = 10.0
PAD_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = BLOCK_HEIGHT - 2.0
OFFSET_X = 12.0
OFFSET_Y = 8.0
CHAMFER_DIST = 2.0

block = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DIST), BLOCK_HEIGHT)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(block, pad)
holes = s3d.grid(2, 2, BLOCK_LENGTH - 2 * OFFSET_X, BLOCK_WIDTH - 2 * OFFSET_Y)
s3d.hole(block, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)