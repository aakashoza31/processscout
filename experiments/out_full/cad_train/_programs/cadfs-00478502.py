import sand3d as s3d

INNER_RADIUS = 10
LOWER_AXIS_Y = 0
UPPER_AXIS_Y = 5
LOWER_ARC_X = 10.45
LOWER_ARC_Y = -1.11
ARC_MID_X = 13.64
ARC_MID_Y = 2.5
UPPER_ARC_X = 10.45
UPPER_ARC_Y = 6.11

profile = s3d.poly([
    (INNER_RADIUS, LOWER_AXIS_Y),
    (LOWER_ARC_X, LOWER_ARC_Y),
    s3d.arc(through=(ARC_MID_X, ARC_MID_Y), to=(UPPER_ARC_X, UPPER_ARC_Y)),
    (INNER_RADIUS, UPPER_AXIS_Y),
])
ring = s3d.revolve("RevolvedRing", profile)
s3d.transform(ring, rx=-90, z=13.64)