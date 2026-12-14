import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 5
POCKET_WIDTH = 5
POCKET_HEIGHT = 2
POCKET_DEPTH = 5

block = s3d.box("Block", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
pocket_frame = s3d.Frame((0, -BOX_DEPTH / 2, BOX_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.pocket(block, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=pocket_frame)