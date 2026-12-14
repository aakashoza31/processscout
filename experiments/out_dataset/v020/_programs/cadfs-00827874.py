import sand3d as s3d
import math
LEFT_X = -92.77
RIGHT_X = 212.03
TOP_Y = 146.48
BOTTOM_Y = -767.92
ARC_END_Y = -450.42
ARC_START_X = 8.83
ARC_START_Y = 95.68
ARC_MID_X = 61.28
ARC_MID_Y = -195.66
PLATE_THICKNESS = 17.526
PLATE_OFFSET = 25.4
CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = (TOP_Y + BOTTOM_Y) / 2
p1 = (ARC_START_X, ARC_START_Y)
p2 = (ARC_MID_X, ARC_MID_Y)
p3 = (RIGHT_X, ARC_END_Y)
det = 2 * (p1[0] * (p2[1] - p3[1]) + p2[0] * (p3[1] - p1[1]) + p3[0] * (p1[1] - p2[1]))
CX = ((p1[0]**2 + p1[1]**2) * (p2[1] - p3[1]) + (p2[0]**2 + p2[1]**2) * (p3[1] - p1[1]) + (p3[0]**2 + p3[1]**2) * (p1[1] - p2[1])) / det
CY = ((p1[0]**2 + p1[1]**2) * (p3[0] - p2[0]) + (p2[0]**2 + p2[1]**2) * (p1[0] - p3[0]) + (p3[0]**2 + p3[1]**2) * (p2[0] - p1[0])) / det
R = math.sqrt((ARC_START_X - CX)**2 + (ARC_START_Y - CY)**2)
START_ANGLE = math.degrees(math.atan2(ARC_END_Y - CY, RIGHT_X - CX))
MID_ANGLE = math.degrees(math.atan2(ARC_MID_Y - CY, ARC_MID_X - CX))
END_ANGLE = math.degrees(math.atan2(ARC_START_Y - CY, ARC_START_X - CX))
if (MID_ANGLE - START_ANGLE) % 360 <= (END_ANGLE - START_ANGLE) % 360:
    ARC_END_ANGLE = START_ANGLE + (END_ANGLE - START_ANGLE) % 360
else:
    ARC_END_ANGLE = START_ANGLE - (START_ANGLE - END_ANGLE) % 360
outline = s3d.poly([(-152.4, 457.2), (-152.4, -457.2), (152.4, -457.2), s3d.arc(center=(CX-CENTER_X, CY-CENTER_Y), r=R, start=START_ANGLE, end=ARC_END_ANGLE)])
plate = s3d.extrude("ParametricPlate", outline, PLATE_THICKNESS)