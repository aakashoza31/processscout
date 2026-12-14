import sand3d as s3d

SIDE = 10
SIDE_POCKET_WIDTH = 4
SIDE_POCKET_HEIGHT = 4
SIDE_POCKET_BOTTOM = 3
SIDE_POCKET_DEPTH = 2
TOP_POCKET_WIDTH = 4
TOP_POCKET_DEPTH = 2

block = s3d.box("Block", SIDE, SIDE, SIDE)
s3d.pocket(block, s3d.rect(SIDE_POCKET_WIDTH, SIDE_POCKET_HEIGHT), depth=SIDE_POCKET_DEPTH, on=s3d.Frame((SIDE / 2, 0, SIDE_POCKET_BOTTOM + SIDE_POCKET_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.pocket(block, s3d.rect(SIDE_POCKET_WIDTH, SIDE_POCKET_HEIGHT), depth=SIDE_POCKET_DEPTH, on=s3d.Frame((0, -SIDE / 2, SIDE_POCKET_BOTTOM + SIDE_POCKET_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.pocket(block, s3d.rect(TOP_POCKET_WIDTH, TOP_POCKET_WIDTH), depth=TOP_POCKET_DEPTH, on=block.face("top"))