import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 12.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 20.0
NUMBER_OF_SLOTS = 8

base = s3d.cylinder("Slotted base", OUTER_DIAMETER, BASE_THICKNESS)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, BASE_THICKNESS * 2)
slot = s3d.at(slot, z=BASE_THICKNESS / 2)
s3d.cut(base, s3d.at(slot, on=s3d.ring(NUMBER_OF_SLOTS, OUTER_DIAMETER / 2 - SLOT_DEPTH / 2)))