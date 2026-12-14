import sand3d as s3d

ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
VERTICAL_LENGTH = 60.0
HORIZONTAL_LENGTH = 60.0
WALL_THICKNESS = 2.0
CHAMFER = 1.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 10.0
SOCKET_DIAMETER = 6.8
SOCKET_DEPTH = 12.0
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_SPACING = 20.0
CLEARANCE_START_OFFSET = 10.0

vertical = s3d.at(s3d.box("upright", ARM_WIDTH, ARM_THICKNESS, VERTICAL_LENGTH), x=-35)
horizontal = s3d.at(s3d.box("crossbar", HORIZONTAL_LENGTH, ARM_THICKNESS, ARM_WIDTH), x=15)
bracket = s3d.join(vertical, horizontal)
s3d.chamfer(bracket, CHAMFER, edges="side", angle=5.0)
notch = s3d.at(s3d.box("notch_tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT), x=-35, z=VERTICAL_LENGTH / 2 - POCKET_HEIGHT / 2)
s3d.cut(bracket, notch)
s3d.hole(bracket, CLEARANCE_HOLE_DIAMETER, depth=ARM_THICKNESS + WALL_THICKNESS, on=s3d.grid(3, 1, CLEARANCE_SPACING, on=s3d.Frame(origin=(15, 0, ARM_WIDTH / 2), normal=(0, 1, 0))))