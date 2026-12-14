import sand3d as s3d

OUTER_DIAMETER = 70.0
WALL_THICKNESS = 2.0
BASE_HEIGHT = 15.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0

base = s3d.cylinder("base", OUTER_DIAMETER, BASE_HEIGHT)
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_WIDTH)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, z=BASE_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(base, slot)