import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
POCKET_WIDTH = 6
POCKET_DEPTH = 6
POCKET_CUT_DEPTH = 5
CHAMFER_SIZE = 0.5

block = s3d.box("Chamfered Block", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.pocket(block, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=block.face("top"))
s3d.chamfer(block, CHAMFER_SIZE)