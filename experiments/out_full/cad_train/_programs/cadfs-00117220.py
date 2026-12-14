import sand3d as s3d

SIDE_LENGTH = 20
BLOCK_DEPTH = 20
HOLE_RADIUS = 3.25
HOLE_DEPTH = 15

block = s3d.box("Block", SIDE_LENGTH, SIDE_LENGTH, BLOCK_DEPTH)
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BLOCK_DEPTH)))
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((0, -SIDE_LENGTH / 2, BLOCK_DEPTH / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(block, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((SIDE_LENGTH / 2, 0, BLOCK_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))