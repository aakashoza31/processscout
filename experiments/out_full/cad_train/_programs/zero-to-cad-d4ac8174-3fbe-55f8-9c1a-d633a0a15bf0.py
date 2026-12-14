import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
PILLAR_DIAMETER = 15.0
OUTER_CHAMFER = 1.5
CORNER_CHAMFER = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_SPACING = 10.0

base = s3d.box("result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
pillar = s3d.cylinder("pillar", PILLAR_DIAMETER, BLOCK_HEIGHT + 5.0)
s3d.join(base, pillar)
s3d.chamfer(base, OUTER_CHAMFER, angle=30)
s3d.hole(base, MOUNT_HOLE_DIA, depth=BLOCK_HEIGHT + 5.0, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, BLOCK_HEIGHT)
s3d.cut(base, s3d.at(slot, y=BLOCK_WIDTH / 2 + 0.1), s3d.at(s3d.copy(slot), y=-BLOCK_WIDTH / 2 - 0.1))
rib = s3d.box("rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * CORNER_CHAMFER, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(8, 1, RIB_SPACING).move(x=-RIB_THICKNESS / 2), z=BLOCK_HEIGHT)
s3d.join(base, ribs)