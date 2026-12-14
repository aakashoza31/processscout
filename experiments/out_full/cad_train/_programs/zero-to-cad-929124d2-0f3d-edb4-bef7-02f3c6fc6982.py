import sand3d as s3d

SHAFT_DIAMETER = 12.0
SHAFT_LENGTH = 30.0
ARM_LENGTH = 35.0
ARM_WIDTH = 10.0
CHAMFER_DISTANCE = 1.0

shaft = s3d.at(s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH), z=SHAFT_DIAMETER / 2)
arm_x = s3d.at(s3d.box("arm_x", ARM_LENGTH, ARM_WIDTH, SHAFT_DIAMETER), z=0)
arm_y = s3d.at(s3d.box("arm_y", ARM_WIDTH, ARM_LENGTH, SHAFT_DIAMETER), z=0)
s3d.join(shaft, arm_x, arm_y)
s3d.chamfer(shaft, CHAMFER_DISTANCE, edges="all", angle=28.65)