import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 12.0
KEY_SLOT_WIDTH = 12.0
KEY_SLOT_HEIGHT = 8.0
KEY_SLOT_DEPTH = 10.0
KEY_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_PITCH = 40.0
CHAMFER_SIZE = 1.0
POCKET_DEPTH = 4.0
POCKET_MARGIN = 5.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.hole(base, BEARING_DIAMETER, depth=BEARING_DEPTH, on=base.face("top"))
slot = s3d.extrude("Key slot cutter", s3d.rect(KEY_SLOT_DEPTH + 2 * CHAMFER_SIZE, KEY_SLOT_WIDTH, r=KEY_FILLET_RADIUS), KEY_SLOT_HEIGHT)
slot = s3d.at(slot, x=BLOCK_LENGTH / 2 - KEY_SLOT_DEPTH / 2 + CHAMFER_SIZE / 2, z=(BLOCK_HEIGHT - KEY_SLOT_HEIGHT) / 2)
s3d.cut(base, slot)
pocket_tool = s3d.extrude("Underside pocket cutter", s3d.rect(BLOCK_LENGTH - 2 * POCKET_MARGIN, BLOCK_WIDTH - 2 * POCKET_MARGIN), POCKET_DEPTH + CHAMFER_SIZE)
pocket_tool = s3d.at(pocket_tool, z=0)
s3d.cut(base, pocket_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_PITCH, HOLE_PITCH))
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=45)