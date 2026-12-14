import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 5
POCKET_LENGTH = 4
POCKET_WIDTH = 4
POCKET_DEPTH = 2

block = s3d.box("Pocketed block", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.pocket(block, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=block.face("top"))