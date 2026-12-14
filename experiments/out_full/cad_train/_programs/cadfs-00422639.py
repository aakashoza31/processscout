import sand3d as s3d

HALF_WIDTH = 75.94
HALF_HEIGHT = 76.18
BORE_RADIUS = 75.9
DEPTH = 177.8

block = s3d.extrude("Block", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), DEPTH)
s3d.hole(block, 2 * BORE_RADIUS)