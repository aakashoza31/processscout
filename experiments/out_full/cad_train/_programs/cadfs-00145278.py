import sand3d as s3d

SIDE = 2.2
HEIGHT = 2.0
HOLE_RADIUS = 1.0
HOLE_DEPTH = 1.5

block = s3d.box("Block", SIDE, SIDE, HEIGHT)
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH)
