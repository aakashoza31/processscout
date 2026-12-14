import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 40
BLOCK_HEIGHT = 20
SLOT_WIDTH = 10
SLOT_LENGTH = 60
HOLE_DIAMETER = 5
HOLE_SPACING = 30
FILLET_RADIUS = 0.5

block = s3d.extrude("Block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BLOCK_HEIGHT + FILLET_RADIUS * 8, on=s3d.Frame((0, 0, -FILLET_RADIUS * 4)))
block = s3d.cut(block, slot_tool)
s3d.fillet(block, FILLET_RADIUS, edges="top")