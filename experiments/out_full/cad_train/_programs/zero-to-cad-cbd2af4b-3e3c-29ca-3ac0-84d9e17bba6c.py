import sand3d as s3d
import math

SLOT_WIDTH_WIDE = 40.0
SLOT_WIDTH_NARROW = 12.0
SLOT_HEIGHT = 30.0
LOFT_HEIGHT = 40.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0

body = s3d.loft("LoftedSlot", s3d.rect(SLOT_WIDTH_NARROW, SLOT_HEIGHT), s3d.at(s3d.rect(SLOT_WIDTH_WIDE, SLOT_HEIGHT), z=LOFT_HEIGHT))
s3d.hole(body, HOLE_DIAMETER, on=[(-8, 0), (4, 0), (16, 0), (28, 0), (40, 0), (52, 0)])