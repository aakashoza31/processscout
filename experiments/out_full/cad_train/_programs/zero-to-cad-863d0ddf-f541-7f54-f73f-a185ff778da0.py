import sand3d as s3d
import math

THICKNESS = 10.0
VERTICAL_LEG = 60.0
HORIZONTAL_LEG = 40.0
FILLET_RADIUS = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 20.0

body = s3d.tube("LBracket", THICKNESS + 2 * HORIZONTAL_LEG, THICKNESS, VERTICAL_LEG)
s3d.fillet(body, FILLET_RADIUS, edges=["top", "bottom"])
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, 2 * THICKNESS), x=THICKNESS / 2 + SLOT_WIDTH / 2, y=SLOT_OFFSET, z=-THICKNESS / 2)
s3d.cut(body, slot)