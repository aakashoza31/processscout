import sand3d as s3d
import math

MODULE = 2.0
TEETH = 44
ADDENDUM = MODULE
DEDENDUM = 1.25 * MODULE
PITCH_DIA = MODULE * TEETH
OUTER_RADIUS = PITCH_DIA / 2 + ADDENDUM
INNER_RADIUS = PITCH_DIA / 2 - DEDENDUM
GEAR_WIDTH = 15.0
RIM_EXTRA = 5.0
RIM_OUTER_RADIUS = OUTER_RADIUS + RIM_EXTRA
CHAMFER_DIST = 2.0
CIRCULAR_PITCH = math.pi * MODULE
TOOTH_THICK = CIRCULAR_PITCH / 2.0
HALF_ANGLE = TOOTH_THICK / (PITCH_DIA / 2)
ANGLE_A = -HALF_ANGLE / 2
ANGLE_B = HALF_ANGLE / 2
TOOTH_EXTRA_DEPTH = 1.0
TOOTH_CUTTER_HEIGHT = GEAR_WIDTH + TOOTH_EXTRA_DEPTH

rim = s3d.tube("Gear", 2 * RIM_OUTER_RADIUS, 2 * INNER_RADIUS, GEAR_WIDTH)
s3d.chamfer(rim, CHAMFER_DIST, edges="top")
tooth_profile = s3d.poly([
    (INNER_RADIUS * math.cos(ANGLE_A), INNER_RADIUS * math.sin(ANGLE_A)),
    (OUTER_RADIUS * math.cos(ANGLE_A), OUTER_RADIUS * math.sin(ANGLE_A)),
    (OUTER_RADIUS * math.cos(ANGLE_B), OUTER_RADIUS * math.sin(ANGLE_B)),
    (INNER_RADIUS * math.cos(ANGLE_B), INNER_RADIUS * math.sin(ANGLE_B)),
])
tooth_cutter = s3d.extrude("Tooth space", tooth_profile, TOOTH_CUTTER_HEIGHT)
tooth_cutters = s3d.at(tooth_cutter, on=s3d.ring(TEETH, 0))
s3d.cut(rim, tooth_cutters)