import sand3d as s3d
import math
ARM_LENGTH = 80.0
ARM_CROSS_HEIGHT = 12.0
TIP_RADIUS = 4.0
ARM_THICKNESS = 8.0
RELIEF_LENGTH = 20.0
RELIEF_WIDTH = 8.0
RELIEF_DEPTH = 6.0
RELIEF_OFFSET = 30.0
PILOT_HOLE_DIAMETER = 3.0
PILOT_HOLE_OFFSET = 15.0
CHAMFER_SIZE = 1.0
arc_cx = (ARM_LENGTH - TIP_RADIUS + ARM_LENGTH) / 2 - (ARM_CROSS_HEIGHT / 2) ** 2 / (2 * TIP_RADIUS) - ARM_LENGTH / 2
arc_cy = ARM_CROSS_HEIGHT / 2 - ARM_CROSS_HEIGHT / 2
arc_r = math.sqrt(((ARM_LENGTH - TIP_RADIUS) - (arc_cx + ARM_LENGTH / 2)) ** 2 + (ARM_CROSS_HEIGHT / 2) ** 2)
arc_a = math.degrees(math.atan2(-ARM_CROSS_HEIGHT / 2, ARM_LENGTH - TIP_RADIUS - (arc_cx + ARM_LENGTH / 2)))
arm_profile = s3d.poly([(-ARM_LENGTH / 2, -ARM_CROSS_HEIGHT / 2), (ARM_LENGTH / 2 - TIP_RADIUS, -ARM_CROSS_HEIGHT / 2), s3d.arc(center=(arc_cx, arc_cy), r=arc_r, start=arc_a, end=-arc_a), (-ARM_LENGTH / 2, ARM_CROSS_HEIGHT / 2)])
arm = s3d.extrude("Arm", arm_profile, ARM_THICKNESS)
s3d.pocket(arm, s3d.rect(RELIEF_LENGTH, RELIEF_WIDTH), depth=RELIEF_DEPTH, on=s3d.Frame((RELIEF_OFFSET + RELIEF_LENGTH / 2 - ARM_LENGTH / 2, -ARM_CROSS_HEIGHT / 2, ARM_THICKNESS)))
s3d.hole(arm, PILOT_HOLE_DIAMETER, on=(PILOT_HOLE_OFFSET - ARM_LENGTH / 2, -ARM_CROSS_HEIGHT / 2))
s3d.chamfer(arm, CHAMFER_SIZE)