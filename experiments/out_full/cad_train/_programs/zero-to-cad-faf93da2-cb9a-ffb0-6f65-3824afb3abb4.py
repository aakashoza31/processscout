import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 15.0
THICKNESS = 2.0
CHAMFER = 0.5

half_width = ARM_WIDTH / 2
arm_end = half_width + ARM_LENGTH
cross = s3d.extrude("Cross", s3d.poly([
    (-half_width, -half_width),
    (-half_width, -arm_end),
    (half_width, -arm_end),
    (half_width, -half_width),
    (arm_end, -half_width),
    (arm_end, half_width),
    (half_width, half_width),
    (half_width, arm_end),
    (-half_width, arm_end),
    (-half_width, half_width),
    (-arm_end, half_width),
    (-arm_end, -half_width),
]), THICKNESS)
s3d.chamfer(cross, CHAMFER, edges="top bottom")