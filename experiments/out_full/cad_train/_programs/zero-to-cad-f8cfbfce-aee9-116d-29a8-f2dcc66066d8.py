import sand3d as s3d
import math

BLOCK_WIDTH = 40
BLOCK_LENGTH = 80
BLOCK_HEIGHT = 20
CENTRAL_HOLE_DIAMETER = 12
OUTER_FILLET_RADIUS = 3
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 12
SLOT_WIDTH = 4
SLOT_HEIGHT = 40
SLOT_DEPTH = 6
SLOT_SPACING = 20

block = s3d.box("Parametric block", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
s3d.fillet(block, OUTER_FILLET_RADIUS, edges="side")
s3d.hole(block, CENTRAL_HOLE_DIAMETER)
s3d.hole(block, MOUNT_HOLE_DIAMETER, on=s3d.Frame((-MOUNT_HOLE_OFFSET, 0, BLOCK_HEIGHT / 2), normal=(0, 1, 0)))
slot_tool = s3d.extrude("side slot cutter", s3d.rect(SLOT_DEPTH + 2, SLOT_WIDTH), SLOT_HEIGHT + 2, both=True)
slot_tool = s3d.at(slot_tool, on=s3d.grid(2, 4, BLOCK_WIDTH - SLOT_DEPTH, SLOT_SPACING))
s3d.cut(block, slot_tool)