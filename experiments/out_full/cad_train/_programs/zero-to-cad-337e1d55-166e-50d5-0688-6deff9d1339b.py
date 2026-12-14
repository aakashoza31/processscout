import sand3d as s3d

ARM_LENGTH = 80.0
ARM_OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 1.5
CHAMFER_SIZE = 0.5
HOLE_DIA = 3.0

arm = s3d.at(s3d.cylinder("Hollow arm", 2 * ARM_OUTER_RADIUS, ARM_LENGTH), rx=90, y=ARM_LENGTH / 2, z=ARM_OUTER_RADIUS)
interior = s3d.at(s3d.cylinder("interior", 2 * (ARM_OUTER_RADIUS - WALL_THICKNESS), ARM_LENGTH - 2 * WALL_THICKNESS), rx=90, y=ARM_LENGTH / 2 - WALL_THICKNESS, z=ARM_OUTER_RADIUS)
s3d.cut(arm, interior)
s3d.hole(arm, HOLE_DIA, on=[s3d.Frame((0, -ARM_LENGTH / 4, ARM_OUTER_RADIUS), normal=(1, 0, 0)), s3d.Frame((0, 0, ARM_OUTER_RADIUS), normal=(1, 0, 0)), s3d.Frame((0, ARM_LENGTH / 4, ARM_OUTER_RADIUS), normal=(1, 0, 0))])
s3d.chamfer(arm, CHAMFER_SIZE)