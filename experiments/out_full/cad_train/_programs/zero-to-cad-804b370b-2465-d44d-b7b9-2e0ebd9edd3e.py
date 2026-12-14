import sand3d as s3d

ARM_LENGTH = 80.0
CROSS_WIDTH = 20.0
CROSS_HEIGHT = 10.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
RELIEF_DIAMETER = 6.0
TIP_CHAMFER_DEPTH = 1.0

cavity_width = CROSS_WIDTH - 2 * WALL_THICKNESS
cavity_height = CROSS_HEIGHT - 2 * WALL_THICKNESS
cavity_length = ARM_LENGTH - 2 * WALL_THICKNESS
relief_offset_x = -CROSS_WIDTH / 4
relief_offset_y = CROSS_HEIGHT / 3

arm = s3d.box("Enclosed hollow arm", CROSS_WIDTH, CROSS_HEIGHT, ARM_LENGTH)
cavity = s3d.at(s3d.box("Shell cavity", cavity_width, cavity_height, cavity_length), z=WALL_THICKNESS)
arm = s3d.cut(arm, cavity)
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, cavity_length), z=WALL_THICKNESS)
arm = s3d.join(arm, rib)
s3d.hole(arm, RELIEF_DIAMETER, depth=3 * WALL_THICKNESS, on=arm.face("bottom").move(x=relief_offset_x, y=relief_offset_y))
s3d.hole(arm, HOLE_DIAMETER)
s3d.chamfer(arm, TIP_CHAMFER_DEPTH, edges="top")