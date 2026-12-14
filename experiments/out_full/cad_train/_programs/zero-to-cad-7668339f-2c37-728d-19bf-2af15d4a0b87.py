import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
FILLET_RADIUS = 5.0

arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=FILLET_RADIUS), ARM_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(arm, boss)