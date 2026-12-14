import sand3d as s3d

HALF_LENGTH = 48.72
HALF_WIDTH = 36.4
BLOCK_DEPTH = 50.8
OFFSET = 25.4
GROOVE_SPACING = 19.05
GROOVE_RADIUS = 15.875
GROOVE_CENTER_Z = 50.8

block_length = 2 * HALF_LENGTH
block_width = 2 * HALF_WIDTH
block = s3d.box("Grooved block", block_length, block_width, BLOCK_DEPTH)
bores = s3d.grid(2, 1, 2 * GROOVE_SPACING, on=s3d.Frame((0, 0, BLOCK_DEPTH / 2)).turn(rx=90))
block = s3d.hole(block, 2 * GROOVE_RADIUS, on=bores, depth=block_width + 2)
