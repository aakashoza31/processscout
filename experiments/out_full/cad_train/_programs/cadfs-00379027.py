import sand3d as s3d
import math

TOP_Y = 101.6
LEFT_X = -721.97
RIGHT_X = 802.03
LEFT_ARC_X = -518.77
RIGHT_ARC_X = 598.83
ARC_MID_X = 40.03
ARC_SAG = 29.32
DEPTH = 25.4

ARC_HALF_CHORD = (RIGHT_ARC_X - LEFT_ARC_X) / 2
ARC_CENTER_Y = (ARC_SAG * ARC_SAG - ARC_HALF_CHORD * ARC_HALF_CHORD) / (2 * ARC_SAG)
ARC_RADIUS = ARC_SAG - ARC_CENTER_Y
RIGHT_ANGLE = math.degrees(math.atan2(-ARC_CENTER_Y, RIGHT_ARC_X - ARC_MID_X))
LEFT_ANGLE = math.degrees(math.atan2(-ARC_CENTER_Y, LEFT_ARC_X - ARC_MID_X))
profile = s3d.poly([
    (LEFT_X - ARC_MID_X, TOP_Y),
    (RIGHT_X - ARC_MID_X, TOP_Y),
    (RIGHT_X - ARC_MID_X, 0),
    (RIGHT_ARC_X - ARC_MID_X, 0),
    s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=RIGHT_ANGLE, end=LEFT_ANGLE),
    (LEFT_ARC_X - ARC_MID_X, 0),
    (LEFT_X - ARC_MID_X, 0),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.transform(part, y=DEPTH, rx=90)
