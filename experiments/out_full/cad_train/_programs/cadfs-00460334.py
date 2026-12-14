import sand3d as s3d
import math

OUTER_RADIUS = 20
INNER_RADIUS = 10
RING_DEPTH = 30
ARM_END_X = 80
ARM_HALF_WIDTH = 5
ARM_DEPTH = 60

arm_start_x = math.sqrt(OUTER_RADIUS ** 2 - ARM_HALF_WIDTH ** 2)
arm_length = ARM_END_X - arm_start_x
arm_center_x = arm_start_x + arm_length / 2
ring = s3d.cylinder("ParametricBracket", 2 * OUTER_RADIUS, RING_DEPTH)
arm = s3d.at(s3d.box("arm", arm_length, 2 * ARM_HALF_WIDTH, ARM_DEPTH), x=arm_center_x)
s3d.join(ring, arm)
s3d.hole(ring, 2 * INNER_RADIUS, depth=RING_DEPTH)