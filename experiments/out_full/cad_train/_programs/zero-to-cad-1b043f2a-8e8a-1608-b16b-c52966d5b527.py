import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 8.0
THROUGH_HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
SLOT_WIDTH = 5.0
SLOT_MARGIN = 10.0
RELIEF_DIAMETER = 10.0
RELIEF_DEPTH = 7.5

arm = s3d.box("Arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
s3d.fillet(arm, FILLET_RADIUS, edges="top")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_LENGTH / 2)
s3d.join(arm, boss)
hole_offset = ARM_WIDTH / 2 - 10.0
holes = s3d.grid(2, 1, 2 * hole_offset)
s3d.hole(arm, THROUGH_HOLE_DIAMETER, on=holes, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
slot_length = ARM_LENGTH - 2 * SLOT_MARGIN
slot_center_z = ARM_LENGTH / 2 + ARM_LENGTH / 2 - SLOT_MARGIN
slot = s3d.at(s3d.box("Side slot", ARM_WIDTH + 2 * FILLET_RADIUS, SLOT_WIDTH, slot_length), z=slot_center_z-slot_length/2)
s3d.cut(arm, slot)
s3d.hole(arm, RELIEF_DIAMETER, depth=RELIEF_DEPTH, on=s3d.Frame((0, 0, ARM_LENGTH / 2 + BOSS_HEIGHT)))