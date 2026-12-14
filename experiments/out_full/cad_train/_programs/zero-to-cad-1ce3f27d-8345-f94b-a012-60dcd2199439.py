import sand3d as s3d

ARM_LENGTH = 100.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_Y = 20.0
HOLE_START_X = -ARM_LENGTH / 2 + 20.0
HOLE_SPACING = 25.0
HOLE_COUNT = 3
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 1.0

arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.cut(arm, s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS * 3), y=ARM_WIDTH / 4, z=-ARM_THICKNESS))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=ARM_LENGTH / 4, z=ARM_THICKNESS / 2)
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING), z=0)
s3d.join(arm, boss, ribs)
s3d.chamfer(arm, CHAMFER_SIZE, angle=20)
