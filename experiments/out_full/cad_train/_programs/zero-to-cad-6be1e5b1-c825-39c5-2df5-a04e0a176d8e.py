import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
THICKNESS = 8.0
CAVITY_RADIUS = 6.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 10.0
SLOT_OFFSET = 6.0
SLOT_SPACING = 8.0
NUM_SLOTS_PER_ARM = 3
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

cross = s3d.extrude("Cross", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2), THICKNESS)
horizontal = s3d.extrude("Horizontal arm", s3d.rect(ARM_LENGTH * 2, ARM_WIDTH), THICKNESS)
s3d.join(cross, horizontal)
s3d.fillet(cross, FILLET_RADIUS, edges="side")
s3d.hole(cross, CAVITY_RADIUS * 2)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 2)
slot_center = ARM_LENGTH - SLOT_OFFSET - SLOT_LENGTH / 2 - (NUM_SLOTS_PER_ARM - 1) * SLOT_SPACING / 2
positive = s3d.grid(NUM_SLOTS_PER_ARM, 1, SLOT_SPACING).move(x=slot_center)
negative = s3d.grid(NUM_SLOTS_PER_ARM, 1, SLOT_SPACING).move(x=-slot_center)
ypositive = s3d.grid(NUM_SLOTS_PER_ARM, 1, SLOT_SPACING).move(y=slot_center)
ynegative = s3d.grid(NUM_SLOTS_PER_ARM, 1, SLOT_SPACING).move(y=-slot_center)
s3d.cut(cross, s3d.at(s3d.copy(slot), on=positive), s3d.at(s3d.copy(slot), on=negative), s3d.at(s3d.copy(slot), on=ypositive, rz=90), s3d.at(s3d.copy(slot), on=ynegative, rz=90))
s3d.delete(slot)
s3d.chamfer(cross, CHAMFER_DISTANCE, edges="bottom")