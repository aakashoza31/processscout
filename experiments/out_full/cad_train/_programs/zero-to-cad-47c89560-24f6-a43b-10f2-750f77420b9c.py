import sand3d as s3d

SHAFT_DIAMETER = 20
COLLAR_OD = 50
COLLAR_LENGTH = 30
SLOT_WIDTH = 5
SLOT_LENGTH = 8
NUM_SLOTS = 4
CHAMFER = 1
RELIEF_DIA = 12
RELIEF_DEPTH = 3

collar = s3d.cylinder("Collar", COLLAR_OD, COLLAR_LENGTH)
s3d.hole(collar, SHAFT_DIAMETER)
slot = s3d.extrude("Slot cutter", s3d.rect(COLLAR_LENGTH, SLOT_WIDTH), SLOT_LENGTH)
slot = s3d.at(slot, z=COLLAR_LENGTH / 2 - SLOT_LENGTH / 2, on=s3d.ring(NUM_SLOTS, COLLAR_OD / 2 - SLOT_LENGTH / 2))
s3d.cut(collar, slot)