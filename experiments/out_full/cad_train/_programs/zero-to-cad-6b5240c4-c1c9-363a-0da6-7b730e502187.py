import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
BOSS_OFFSET_FROM_BASE = 5.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
SPRING_PIN_HOLE_RADIUS = 4.0
HOLE_OFFSET_ALONG = 40.0

arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_SIZE), ARM_THICKNESS)
boss_center_x = -ARM_LENGTH / 2 + BOSS_OFFSET_FROM_BASE + BOSS_RADIUS
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=boss_center_x, z=ARM_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(arm, boss)
hole_center_x = -ARM_LENGTH / 2 + HOLE_OFFSET_ALONG
s3d.hole(arm, 2 * SPRING_PIN_HOLE_RADIUS, on=(hole_center_x, 0))