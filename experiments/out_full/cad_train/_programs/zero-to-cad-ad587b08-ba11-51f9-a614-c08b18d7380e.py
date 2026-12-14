import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 12.0

part = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
s3d.hole(part, HOLE_DIAMETER)
s3d.pocket(part, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BLOCK_HEIGHT, on=part.face("top").move(y=SLOT_OFFSET))
s3d.chamfer(part, CHAMFER_SIZE, edges="bottom")