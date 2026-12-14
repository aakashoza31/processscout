import sand3d as s3d
import math

BASE_RADIUS = 125
EXTRUSION_DEPTH = 250
START_OFFSET = 25
DRAFT_ANGLE = 8
SLOT_WIDTH = 40
SLOT_DEPTH = 200

body = s3d.extrude("Drafted body", s3d.circle(BASE_RADIUS * 2), EXTRUSION_DEPTH, taper=DRAFT_ANGLE)
body = s3d.at(body, z=START_OFFSET)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, EXTRUSION_DEPTH + 2), y=SLOT_DEPTH / 2, z=START_OFFSET - 1)
s3d.cut(body, slot)