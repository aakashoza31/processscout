import sand3d as s3d
import math

ARC_RADIUS = 6.0
ARC_HALF_HEIGHT = 4.0
WEB_X = 14.5
OUTER_X = 17.0
WEB_TOP_Y = 15.0
ARC_JOIN_Y = 7.65
HALF_DEPTH = 300.0
DEPTH = 2.0 * HALF_DEPTH
ARC_ANGLE = math.degrees(math.atan2(ARC_HALF_HEIGHT, math.sqrt(ARC_RADIUS ** 2 - ARC_HALF_HEIGHT ** 2)))

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=ARC_RADIUS, start=ARC_ANGLE, end=360-ARC_ANGLE),
    (WEB_X, -ARC_JOIN_Y),
    (WEB_X, -WEB_TOP_Y),
    (OUTER_X, -WEB_TOP_Y),
    (OUTER_X, WEB_TOP_Y),
    (WEB_X, WEB_TOP_Y),
    (WEB_X, ARC_JOIN_Y),
])
profile_solid = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(profile_solid, z=0)
s3d.transform(profile_solid, x=-(WEB_X+OUTER_X)/2, y=0, z=-HALF_DEPTH)
