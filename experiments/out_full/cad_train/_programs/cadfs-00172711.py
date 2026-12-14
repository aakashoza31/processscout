import sand3d as s3d
import math
AXIS_X = -44.85
INNER_X = -11.47
BOTTOM_Y = -37.99
TOP_Y = 55.87
ARC_MID_X = 18.59
ARC_MID_Y = 8.94
INNER_RADIUS = INNER_X - AXIS_X
P0 = (INNER_X, BOTTOM_Y)
P1 = (ARC_MID_X, ARC_MID_Y)
P2 = (INNER_X, TOP_Y)
DET = 2 * (P0[0] * (P1[1] - P2[1]) + P1[0] * (P2[1] - P0[1]) + P2[0] * (P0[1] - P1[1]))
CIRCLE_X = ((P0[0]**2 + P0[1]**2) * (P1[1] - P2[1]) + (P1[0]**2 + P1[1]**2) * (P2[1] - P0[1]) + (P2[0]**2 + P2[1]**2) * (P0[1] - P1[1])) / DET
CIRCLE_Y = ((P0[0]**2 + P0[1]**2) * (P2[0] - P1[0]) + (P1[0]**2 + P1[1]**2) * (P0[0] - P2[0]) + (P2[0]**2 + P2[1]**2) * (P1[0] - P0[0])) / DET
ARC_RADIUS = math.sqrt((P0[0] - CIRCLE_X)**2 + (P0[1] - CIRCLE_Y)**2)
START_ANGLE = math.degrees(math.atan2(P0[1] - CIRCLE_Y, P0[0] - CIRCLE_X))
END_ANGLE = math.degrees(math.atan2(P2[1] - CIRCLE_Y, P2[0] - CIRCLE_X))
MID_ANGLE = math.degrees(math.atan2(P1[1] - CIRCLE_Y, P1[0] - CIRCLE_X))
ARC_END = END_ANGLE if (MID_ANGLE - START_ANGLE) % 360 <= (END_ANGLE - START_ANGLE) % 360 else END_ANGLE - 360
PROFILE = s3d.poly([
    (INNER_RADIUS, BOTTOM_Y),
    s3d.arc(center=(CIRCLE_X - AXIS_X, CIRCLE_Y), r=ARC_RADIUS, start=START_ANGLE, end=ARC_END),
    (INNER_RADIUS, TOP_Y),
])
SOLID = s3d.revolve("RevolvedSketch", PROFILE)
