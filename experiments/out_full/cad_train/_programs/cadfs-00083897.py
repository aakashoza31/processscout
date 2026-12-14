import sand3d as s3d

BASE_RADIUS = 6.0
BASE_HEIGHT = 1.0
STEM_RADIUS = 3.15
STEM_START = BASE_HEIGHT
STEM_HEIGHT = 9.0
OUTER_RADIUS = 3.55
OUTER_START = 2.5
OUTER_END = 9.0
OUTER_HEIGHT = OUTER_END - OUTER_START
COLLAR_RADIUS = 4.0
COLLAR_START = 9.0
COLLAR_HEIGHT = 2.0
COLLAR_CHAMFER = 0.6
SLOT_HALF_LENGTH = 4.0
SLOT_HALF_WIDTH = 0.6
SLOT_BOTTOM = BASE_HEIGHT
SLOT_TOP = COLLAR_START + COLLAR_HEIGHT
SLOT_HEIGHT = SLOT_TOP - SLOT_BOTTOM
SLOT_CHAMFER = 0.3

part = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_HEIGHT)
stem = s3d.at(s3d.cylinder("stem", 2 * STEM_RADIUS, STEM_HEIGHT), z=STEM_START)
s3d.join(part, stem)
outer = s3d.at(s3d.cylinder("outer body", 2 * OUTER_RADIUS, OUTER_HEIGHT), z=OUTER_START)
s3d.join(part, outer)
collar = s3d.chamfer(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), COLLAR_CHAMFER, angle=30)
collar = s3d.at(collar, z=COLLAR_START)
s3d.join(part, collar)
slot = s3d.at(s3d.box("slot tool", 2 * SLOT_HALF_LENGTH, 2 * SLOT_HALF_WIDTH, SLOT_HEIGHT), z=SLOT_BOTTOM)
s3d.cut(part, slot)
s3d.chamfer(part, SLOT_CHAMFER, angle=50)