import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 10.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0

block = s3d.extrude("block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
s3d.pocket(block, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, chamfer=CHAMFER_SIZE), depth=POCKET_DEPTH, on=block.face("top"))
s3d.hole(block, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * SLOT_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=BLOCK_HEIGHT)
s3d.join(block, ribs)
slot = s3d.box("slot", BLOCK_HEIGHT / 2 + 1, SLOT_WIDTH, SLOT_LENGTH)
slots = s3d.at(slot, on=[s3d.Frame((-BLOCK_LENGTH / 2 + (BLOCK_HEIGHT / 2 + 1) / 2, 0, 0)), s3d.Frame((BLOCK_LENGTH / 2 - (BLOCK_HEIGHT / 2 + 1) / 2, 0, 0))])
s3d.cut(block, slots)
