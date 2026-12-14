import sand3d as s3d
import math

HALF_WIDTH = 200
ARC_END_X = 198.5
ARC_END_Y = -29.96
ARC_MID_Y = -25.0
EXTRUSION_DEPTH = 15

CIRCLE_CENTER_Y = (ARC_END_X ** 2 + ARC_END_Y ** 2 - ARC_MID_Y ** 2) / (2 * (ARC_MID_Y - ARC_END_Y))
CIRCLE_RADIUS = math.sqrt(ARC_END_X ** 2 + (ARC_END_Y - CIRCLE_CENTER_Y) ** 2)
RIGHT_ANGLE = math.degrees(math.atan2(ARC_END_Y - CIRCLE_CENTER_Y, ARC_END_X))
LEFT_ANGLE = math.degrees(math.atan2(ARC_END_Y - CIRCLE_CENTER_Y, -ARC_END_X))
Y_OFFSET = -ARC_MID_Y / 2

profile = s3d.poly([
    (-HALF_WIDTH, Y_OFFSET),
    (HALF_WIDTH, Y_OFFSET),
    s3d.arc(center=(0, CIRCLE_CENTER_Y + Y_OFFSET), r=CIRCLE_RADIUS, start=RIGHT_ANGLE, end=LEFT_ANGLE),
])
s3d.extrude("ParametricExtrusion", profile, EXTRUSION_DEPTH)