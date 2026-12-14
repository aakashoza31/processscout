import sand3d as s3d

BLOCK_WIDTH = 40
BLOCK_DEPTH = 40
BLOCK_HEIGHT = 40
POCKET_WIDTH = BLOCK_WIDTH / 2
POCKET_DEPTH = BLOCK_DEPTH / 2
POCKET_HEIGHT = BLOCK_HEIGHT / 2

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
pocket = s3d.at(s3d.box("Corner pocket", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT), x=POCKET_WIDTH / 2, y=POCKET_DEPTH / 2, z=BLOCK_HEIGHT / 2)
s3d.cut(block, pocket)
triangle = s3d.extrude("Corner prism", s3d.poly([(0, 0), (POCKET_WIDTH, 0), (POCKET_WIDTH, POCKET_DEPTH)]), POCKET_HEIGHT)
triangle = s3d.at(triangle, x=0, y=0, z=POCKET_HEIGHT)
s3d.join(block, triangle)