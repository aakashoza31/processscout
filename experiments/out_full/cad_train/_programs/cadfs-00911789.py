import sand3d as s3d

HALF_WIDTH = 50
BLOCK_WIDTH = 2 * HALF_WIDTH
BORE_RADIUS = 25.5
PIPE_OUTER_RADIUS = 30
PIPE_HEIGHT = 45
BORE_LENGTH = BLOCK_WIDTH + 2 * HALF_WIDTH

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_WIDTH, BLOCK_WIDTH)
pipe = s3d.at(s3d.cylinder("Pipe", 2 * PIPE_OUTER_RADIUS, PIPE_HEIGHT), z=BLOCK_WIDTH)
s3d.join(block, pipe)
s3d.hole(block, 2 * BORE_RADIUS, on=s3d.Frame((0, 0, HALF_WIDTH), (0, 1, 0)))
s3d.hole(block, 2 * BORE_RADIUS, on=s3d.Frame((0, 0, BLOCK_WIDTH), (0, 0, 1)), depth=PIPE_HEIGHT + 2)