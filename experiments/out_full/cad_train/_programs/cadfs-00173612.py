import sand3d as s3d
import math

APEX_X = 0.0
APEX_Y = 30.59
LEFT_X = -31.16
LEFT_Y = 0.0
RIGHT_X = 35.41
RIGHT_Y = 0.0
ARC_MID_X = 2.12
ARC_MID_Y = -15.13
EXTRUSION_DEPTH = 25.0

ARC_CX = (LEFT_X + RIGHT_X) / 2
ARC_CY = (ARC_MID_Y ** 2 - (LEFT_X - ARC_CX) ** 2) / (2 * ARC_MID_Y)
ARC_R = math.hypot(LEFT_X - ARC_CX, ARC_CY)
ARC_START = math.degrees(math.atan2(LEFT_Y - ARC_CY, LEFT_X - ARC_CX)) % 360
ARC_END = math.degrees(math.atan2(RIGHT_Y - ARC_CY, RIGHT_X - ARC_CX)) % 360
profile = s3d.poly([
    (APEX_X, APEX_Y),
    (LEFT_X, LEFT_Y),
    s3d.arc(center=(ARC_CX, ARC_CY), r=ARC_R, start=ARC_START, end=ARC_END),
    (RIGHT_X, RIGHT_Y),
])
shape = s3d.extrude("ExtrudedArcProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(shape, z=EXTRUSION_DEPTH / 2)
