import sand3d as s3d
import math

THICKNESS = 1.4
OFFSET = 25.0
HUB_RADIUS = 5.1
ARM_WIDTH = 2.0
TIP_RADIUS = 0.75
TIP_CENTER_RADIUS = 75.0
ARM_COUNT = 7

hub = s3d.cylinder("Radial part", HUB_RADIUS * 2, THICKNESS)
arm_start_radius = HUB_RADIUS - ARM_WIDTH / 2
arm_end_radius = TIP_CENTER_RADIUS
arm_length = arm_end_radius - arm_start_radius
arm_center_radius = (arm_start_radius + arm_end_radius) / 2
arms = s3d.at(s3d.box("Arm", arm_length, ARM_WIDTH, THICKNESS), on=s3d.ring(ARM_COUNT, arm_center_radius))
tips = s3d.at(s3d.cylinder("Tip", TIP_RADIUS * 2, THICKNESS), on=s3d.ring(ARM_COUNT, TIP_CENTER_RADIUS))
part = s3d.join(hub, arms, tips)
s3d.at(part, z=OFFSET)