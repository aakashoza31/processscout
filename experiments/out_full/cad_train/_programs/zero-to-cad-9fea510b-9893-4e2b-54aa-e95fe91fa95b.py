import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
PIVOT_DIAMETER = 8.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(arm, PIVOT_DIAMETER, on=arm.face("+X").move(y=ARM_THICKNESS / 2))