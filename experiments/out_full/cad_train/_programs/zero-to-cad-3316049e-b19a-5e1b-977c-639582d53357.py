import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_HEIGHT = 15.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 6.0
BOSS_RADIUS = 4.0
SLOT_WIDTH = 5.0
SLOT_MARGIN = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_Y = -ARM_HEIGHT / 4
RIB_THICKNESS = 2.0

arm = s3d.box("Arm", ARM_WIDTH, ARM_HEIGHT, ARM_LENGTH)
notch = s3d.at(s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, ARM_LENGTH + 2.0), x=ARM_WIDTH / 2 - NOTCH_WIDTH / 2, y=0, z=-1.0)
s3d.cut(arm, notch)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, ARM_HEIGHT - 2 * SLOT_MARGIN, ARM_LENGTH + 2.0), x=SLOT_MARGIN + SLOT_WIDTH / 2, z=-1.0)
s3d.cut(arm, slot)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, ARM_HEIGHT, ARM_LENGTH), x=ARM_WIDTH / 2 + RIB_THICKNESS / 2)
s3d.join(arm, rib)
s3d.hole(arm, HOLE_DIAMETER, on=(0, HOLE_OFFSET_Y))