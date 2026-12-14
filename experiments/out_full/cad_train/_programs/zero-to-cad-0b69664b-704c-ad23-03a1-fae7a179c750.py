import sand3d as s3d

BASE_LENGTH = 80
BASE_WIDTH = 30
BASE_HEIGHT = 8
SLOT_LENGTH = 60
SLOT_WIDTH = 6
SLOT_START_Z = 4
SLOT_DEPTH = 8

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_START_Z)
s3d.cut(base, slot)