import sand3d as s3d

CROSS_ARM_LENGTH = 60.0
CROSS_ARM_WIDTH = 20.0
BASE_THICKNESS = 5.0
SHELL_THICKNESS = 0.9
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
HOLE_MARGIN = 3.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0

arm_reach = CROSS_ARM_LENGTH / 2 - CROSS_ARM_WIDTH / 2 - HOLE_MARGIN
cavity_arm_length = CROSS_ARM_LENGTH - 2 * SHELL_THICKNESS
cavity_arm_width = CROSS_ARM_WIDTH - 2 * SHELL_THICKNESS
cavity_height = BASE_THICKNESS - 2 * SHELL_THICKNESS
cavity_bottom = SHELL_THICKNESS
vertical = s3d.extrude("vertical arm", s3d.rect(CROSS_ARM_WIDTH, CROSS_ARM_LENGTH), BASE_THICKNESS)
horizontal = s3d.extrude("horizontal arm", s3d.rect(CROSS_ARM_LENGTH, CROSS_ARM_WIDTH), BASE_THICKNESS)
body = s3d.join(vertical, horizontal)
cavity_vertical = s3d.at(s3d.extrude("vertical cavity", s3d.rect(cavity_arm_width, cavity_arm_length), cavity_height), z=cavity_bottom)
cavity_horizontal = s3d.at(s3d.extrude("horizontal cavity", s3d.rect(cavity_arm_length, cavity_arm_width), cavity_height), z=cavity_bottom)
s3d.cut(body, s3d.join(cavity_vertical, cavity_horizontal))
rib = s3d.at(s3d.box("central rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, arm_reach, start=0, angle=360).turn(rz=45), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))