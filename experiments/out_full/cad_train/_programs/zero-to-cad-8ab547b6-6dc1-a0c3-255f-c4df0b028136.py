import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 4.0
ARM_THICKNESS = 6.0
ARM_WIDTH = 20.0
ARM_LENGTH = 30.0
ARM_CURVE_RADIUS = 12.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 10.0
CHAMFER_SIZE = 0.8

arm_y = BASE_DEPTH / 2 - ARM_THICKNESS / 2
arm_z = BASE_THICKNESS - 0.5
arc_cx = 5.4
arc_cy = 42.6
arc_radius = math.hypot(ARM_THICKNESS - arc_cx, ARM_LENGTH - arc_cy)
arc_start = math.degrees(math.atan2(ARM_LENGTH - arc_cy, ARM_THICKNESS - arc_cx))
arc_end = math.degrees(math.atan2(ARM_LENGTH + 2 * ARM_CURVE_RADIUS - arc_cy, -arc_cx))
base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
arm_profile = s3d.poly([
    (0, 0),
    (ARM_THICKNESS, 0),
    (ARM_THICKNESS, ARM_LENGTH),
    s3d.arc(center=(arc_cx, arc_cy), r=arc_radius, start=arc_start, end=arc_end),
    (0, ARM_CURVE_RADIUS),
])
arm = s3d.at(s3d.extrude("arm", arm_profile, ARM_WIDTH), y=arm_y, z=arm_z)
s3d.hole(arm, HOLE_DIAMETER, on=s3d.grid(6, 1, HOLE_SPACING).move(y=arm_y))
s3d.join(arm, base)
s3d.chamfer(arm, CHAMFER_SIZE, angle=30)
