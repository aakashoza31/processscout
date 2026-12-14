import sand3d as s3d

HUB_WIDTH = 30.0
ARM_LENGTH = 30.0
ARM_WIDTH = 15.0
FLEXIBLE_REGION_LENGTH = 10.0
THICKNESS = 10.0
CENTRAL_APERTURE_DIAMETER = 20.0
LATCH_LENGTH = 12.0
LATCH_WIDTH = 8.0
FILLET_RADIUS = 0.5
SLOT_WIDTH = 4.0
SLOT_OFFSET = 5.0

TOTAL_ARM_LEN = ARM_LENGTH + FLEXIBLE_REGION_LENGTH
SLOT_LENGTH = HUB_WIDTH / 2 - SLOT_OFFSET
OFFSET = HUB_WIDTH / 2 - ARM_WIDTH / 2

result = s3d.extrude("hub", s3d.rect(HUB_WIDTH, HUB_WIDTH, r=FILLET_RADIUS), THICKNESS)

def make_arm(x, y):
    arm = s3d.extrude("arm", s3d.rect(ARM_WIDTH, TOTAL_ARM_LEN), THICKNESS)
    latch = s3d.extrude("latch", s3d.rect(LATCH_WIDTH, LATCH_LENGTH), THICKNESS)
    latch = s3d.at(latch, x=ARM_WIDTH / 2 + LATCH_WIDTH / 2, y=TOTAL_ARM_LEN / 2 - LATCH_LENGTH / 2)
    s3d.join(arm, latch)
    return s3d.at(arm, x=x, y=y, z=THICKNESS / 2)

s3d.join(result, make_arm(OFFSET, 0), make_arm(-OFFSET, 0), make_arm(0, OFFSET), make_arm(0, -OFFSET))

slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS / 2)
slot = s3d.at(slot, z=THICKNESS + THICKNESS / 4)
s3d.cut(result, s3d.at(s3d.copy(slot), x=HUB_WIDTH / 4), s3d.at(s3d.copy(slot), x=-HUB_WIDTH / 4), s3d.at(s3d.copy(slot), y=HUB_WIDTH / 4), s3d.at(slot, y=-HUB_WIDTH / 4))
s3d.hole(result, CENTRAL_APERTURE_DIAMETER)
