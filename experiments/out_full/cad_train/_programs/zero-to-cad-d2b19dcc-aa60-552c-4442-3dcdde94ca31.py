import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 20.0
POCKET_LENGTH = 50.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 8.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 12.0
CORNER_HOLE_DIAMETER = 4.0
CORNER_HOLE_OFFSET = 12.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 6.0
RIB_WIDTH = 30.0

block = s3d.at(s3d.extrude("Block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS, both=True), z=BLOCK_THICKNESS / 2 + RIB_HEIGHT)
s3d.pocket(block, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=FILLET_RADIUS), depth=POCKET_DEPTH, on=block.face("top"))
blind_spacing_x = BLOCK_LENGTH - 2 * CORNER_HOLE_OFFSET
blind_spacing_y = BLOCK_WIDTH - 2 * CORNER_HOLE_OFFSET
top = block.face("top")
s3d.hole(block, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(2, 2, blind_spacing_x, blind_spacing_y, on=top))
through_spacing_x = BLOCK_LENGTH - CORNER_HOLE_OFFSET
through_spacing_y = BLOCK_WIDTH - CORNER_HOLE_OFFSET
s3d.hole(block, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, through_spacing_x, through_spacing_y, on=top))
rib = s3d.box("UndersideRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(block, rib)
s3d.chamfer(block, CHAMFER_SIZE, angle=30)