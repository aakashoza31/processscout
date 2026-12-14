import sand3d as s3d

RADIUS = 17.75
STRAIGHT_LENGTH = 55
OFFSET = 25
THICKNESS = 1
ARC_SEGMENTS = 64

CENTER_X = (STRAIGHT_LENGTH - RADIUS) / 2
profile = s3d.poly([
    s3d.arc(center=(-CENTER_X, 0), r=RADIUS, start=-90, end=-270),
    (STRAIGHT_LENGTH - CENTER_X, RADIUS),
    (STRAIGHT_LENGTH - CENTER_X, -RADIUS),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)