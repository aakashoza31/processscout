import sand3d as s3d

HALF_WIDTH = 40
BLOCK_WIDTH = 2 * HALF_WIDTH
BLOCK_DEPTH = 50
POST_RADIUS = 10
POST_HEIGHT = 30
HOLE_CENTER_HEIGHT = 15
HOLE_RADIUS = 8.66
HOLE_DEPTH = 15
HOLE_EXTRA = 1
BASE_SHIFT = BLOCK_DEPTH / 2

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_WIDTH, BLOCK_DEPTH)
post = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_HEIGHT), z=BLOCK_DEPTH)
s3d.join(block, post)
profile = s3d.poly([(-HOLE_RADIUS, 5), (-HOLE_RADIUS, -5), (0, -10), (HOLE_RADIUS, -5), (HOLE_RADIUS, 5), (0, 10)])
side = s3d.Frame((HALF_WIDTH - HOLE_DEPTH, 0, HOLE_CENTER_HEIGHT + BASE_SHIFT), normal=(1, 0, 0), up=(0, 0, 1))
cutter = s3d.extrude("Hexagonal side recess", profile, HOLE_DEPTH + HOLE_EXTRA, on=side)
s3d.cut(block, cutter)