import sand3d as s3d

MAX_DIMENSION = 100.0
CORE_WIDTH = 30.0
CORE_HEIGHT = 30.0
CORE_THICKNESS = 10.0
ARM_LENGTH = 30.0
ARM_WIDTH = 15.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = CORE_THICKNESS - 2.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
HOLES_X_COUNT = 2
HOLES_Y_COUNT = 2
EDGE_CHAMFER = 1.0
CLEARANCE = 2.0

cross = s3d.box("Cross", CORE_WIDTH, CORE_HEIGHT, CORE_THICKNESS)
arm_x_plus = s3d.at(s3d.box("Positive X arm", ARM_LENGTH, ARM_WIDTH, CORE_THICKNESS), x=CORE_WIDTH / 2 + ARM_LENGTH / 2)
arm_x_minus = s3d.at(s3d.box("Negative X arm", ARM_LENGTH, ARM_WIDTH, CORE_THICKNESS), x=-CORE_WIDTH / 2 - ARM_LENGTH / 2)
arm_y_plus = s3d.at(s3d.box("Positive Y arm", ARM_WIDTH, ARM_LENGTH, CORE_THICKNESS), y=CORE_HEIGHT / 2 + ARM_LENGTH / 2)
arm_y_minus = s3d.at(s3d.box("Negative Y arm", ARM_WIDTH, ARM_LENGTH, CORE_THICKNESS), y=-CORE_HEIGHT / 2 - ARM_LENGTH / 2)
s3d.join(cross, arm_x_plus, arm_x_minus, arm_y_plus, arm_y_minus)
s3d.chamfer(cross, EDGE_CHAMFER, angle=30)

x_plus = s3d.Frame((43, 0, 5), normal=(-1, 0, 0), up=(0, 0, 1))
x_minus = s3d.Frame((-43, 0, 5), normal=(1, 0, 0), up=(0, 0, 1))
y_plus = s3d.Frame((0, 43, 5), normal=(0, -1, 0), up=(0, 0, 1))
y_minus = s3d.Frame((0, -43, 5), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_X_COUNT, HOLES_Y_COUNT, HOLE_SPACING_X, HOLE_SPACING_Y, on=x_plus))
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_X_COUNT, HOLES_Y_COUNT, HOLE_SPACING_X, HOLE_SPACING_Y, on=x_minus))
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_X_COUNT, HOLES_Y_COUNT, HOLE_SPACING_X, HOLE_SPACING_Y, on=y_plus))
s3d.hole(cross, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_X_COUNT, HOLES_Y_COUNT, HOLE_SPACING_X, HOLE_SPACING_Y, on=y_minus))