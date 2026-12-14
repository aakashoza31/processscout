import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SPLIT_GAP = 1.0
BOSS_RADIUS = 8.0
BOSS_LENGTH = 12.0
THREAD_HOLE_DIAMETER = 5.0
THREAD_HOLE_DEPTH = 30.0
CHAMFER_SIZE = 0.2

arm = s3d.box("SplitValveActuatorArm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_LENGTH), z=ARM_THICKNESS)
s3d.join(arm, boss)
s3d.cut(arm, s3d.at(s3d.box("split", SPLIT_GAP, ARM_WIDTH, ARM_THICKNESS + 2), z=0))
s3d.hole(arm, THREAD_HOLE_DIAMETER, depth=THREAD_HOLE_DEPTH)
s3d.chamfer(arm, CHAMFER_SIZE, edges="all")