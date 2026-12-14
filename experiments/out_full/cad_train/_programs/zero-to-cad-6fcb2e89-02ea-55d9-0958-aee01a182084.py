import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SHOULDER_RADIUS = 12.0
SHOULDER_LENGTH = 15.0
FILLET_RADIUS = 0.5
BOSS_DIAMETER = 8.0
BOSS_HEIGHT = 12.0
THREAD_DIAMETER = 6.0
THREAD_PITCH = 1.5

arm = s3d.box("Part", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
s3d.fillet(arm, FILLET_RADIUS, edges="side")
shoulder = s3d.at(s3d.cylinder("Shoulder", 2 * SHOULDER_RADIUS, SHOULDER_LENGTH), z=ARM_LENGTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_LENGTH + SHOULDER_LENGTH)
s3d.join(arm, shoulder, boss)
s3d.hole(arm, THREAD_DIAMETER, on=(0, 0))