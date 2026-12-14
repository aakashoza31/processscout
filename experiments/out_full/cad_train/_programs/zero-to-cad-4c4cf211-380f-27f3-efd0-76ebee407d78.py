import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 12.0

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
pocket = s3d.extrude("Pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH)
pocket = s3d.at(pocket, z=BLOCK_HEIGHT - POCKET_DEPTH)
s3d.hole(pocket, POCKET_WIDTH / 2)
s3d.cut(block, pocket)
