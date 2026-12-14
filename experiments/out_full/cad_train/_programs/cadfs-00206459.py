import sand3d as s3d

LEFT_X = -47.86
RIGHT_X = 10.56
PROFILE_HEIGHT = 29.71
ARC_CENTER_Y = 15.28
ARC_END_OFFSET = 6.4
ARC_BULGE = 5.29
EXTRUSION_DEPTH = 25.4
ARC_RADIUS = (ARC_END_OFFSET**2 + ARC_BULGE**2) / (2 * ARC_BULGE)

profile = s3d.poly([
    (LEFT_X, 0),
    (RIGHT_X, 0),
    (RIGHT_X, ARC_CENTER_Y - ARC_END_OFFSET),
    s3d.arc(center=(RIGHT_X, ARC_CENTER_Y), r=ARC_RADIUS, start=-90, end=90),
    (RIGHT_X, PROFILE_HEIGHT),
    (LEFT_X, PROFILE_HEIGHT),
    (LEFT_X, ARC_CENTER_Y + ARC_END_OFFSET),
    s3d.arc(center=(LEFT_X, ARC_CENTER_Y), r=ARC_RADIUS, start=90, end=270),
])
profile_solid = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(profile_solid, x=-(LEFT_X + RIGHT_X) / 2)
