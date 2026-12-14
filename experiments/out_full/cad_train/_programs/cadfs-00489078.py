import sand3d as s3d
import math
STRAIGHT_X = -7.28
HALF_HEIGHT = 9.1
ARC_MID_X = 12.54
DEPTH = 11.2
ARC_CENTER_X = (ARC_MID_X ** 2 - STRAIGHT_X ** 2 - HALF_HEIGHT ** 2) / (2 * (ARC_MID_X - STRAIGHT_X))
ARC_RADIUS = math.hypot(STRAIGHT_X - ARC_CENTER_X, HALF_HEIGHT)
START_ANGLE = math.degrees(math.atan2(-HALF_HEIGHT, STRAIGHT_X - ARC_CENTER_X))
END_ANGLE = math.degrees(math.atan2(HALF_HEIGHT, STRAIGHT_X - ARC_CENTER_X))
profile = s3d.poly([s3d.arc(center=(ARC_CENTER_X, 0), r=ARC_RADIUS, start=START_ANGLE, end=END_ANGLE), (STRAIGHT_X, HALF_HEIGHT), (STRAIGHT_X, -HALF_HEIGHT)])
shape = s3d.extrude("D_profile", profile, DEPTH, both=True)
s3d.at(shape, x=-(STRAIGHT_X + ARC_MID_X) / 2, z=DEPTH / 2)