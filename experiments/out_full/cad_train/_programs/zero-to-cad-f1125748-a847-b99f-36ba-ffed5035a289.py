import sand3d as s3d
OVERALL_LENGTH = 80
ARM_WIDTH = 30
THICK_BASE = 12
THICK_TIP = 6
RELIEF_WIDTH = 12
RELIEF_DEPTH = 4
RELIEF_OFFSET = 30
THREAD_DIAMETER = 8
THREAD_LENGTH = 12
THREAD_OFFSET = 50
MOUNT_HOLE_DIA = 5
CHAMFER_SIZE = 0.5
arm = s3d.extrude("Arm", s3d.poly([(0, 0), (OVERALL_LENGTH, 0), (OVERALL_LENGTH, THICK_TIP), (0, THICK_BASE)]), ARM_WIDTH)
relief = s3d.box("relief tool", RELIEF_WIDTH, ARM_WIDTH + 2, RELIEF_DEPTH)
relief = s3d.at(relief, x=RELIEF_OFFSET, z=ARM_WIDTH - RELIEF_DEPTH)
arm = s3d.cut(arm, relief)
s3d.hole(arm, THREAD_DIAMETER, depth=THREAD_LENGTH, on=s3d.Frame((THREAD_OFFSET, 0, ARM_WIDTH)).turn(rx=180))
s3d.hole(arm, MOUNT_HOLE_DIA, on=s3d.Frame((0, 0, ARM_WIDTH / 2)).turn(ry=90))
s3d.chamfer(arm, CHAMFER_SIZE, angle=30)