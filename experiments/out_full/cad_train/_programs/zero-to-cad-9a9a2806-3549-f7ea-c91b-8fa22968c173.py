import sand3d as s3d

ARM_LENGTH = 35.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
CENTRAL_CAVITY_WIDTH = 15.0
CENTRAL_CAVITY_HEIGHT = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 2.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5

arm_pos = ARM_LENGTH / 2 + ARM_WIDTH / 2
cross = s3d.box("cross", ARM_WIDTH, ARM_WIDTH, THICKNESS)
arms = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, THICKNESS), on=s3d.grid(1, 2, 0, arm_pos * 2))
side_arms = s3d.at(s3d.box("side arm", ARM_LENGTH, ARM_WIDTH, THICKNESS), on=s3d.grid(2, 1, arm_pos * 2))
s3d.join(cross, arms, side_arms)
s3d.hole(cross, HOLE_DIAMETER, on=s3d.ring(4, arm_pos))
s3d.cut(cross, s3d.at(s3d.box("cavity", CENTRAL_CAVITY_WIDTH, CENTRAL_CAVITY_HEIGHT, THICKNESS + 2), z=-1))
s3d.chamfer(cross, CHAMFER_SIZE)
