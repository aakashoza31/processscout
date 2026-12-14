import sand3d as s3d

LENGTH = 72
NOSE_START = 57
BODY_RADIUS = 3.8
TIP_RADIUS = 0.5
ARC_MID_X = 64.68
ARC_MID_R = 2.97

profile = s3d.poly([
    (0, 0),
    (BODY_RADIUS, 0),
    (BODY_RADIUS, NOSE_START),
    s3d.arc(through=(ARC_MID_R, ARC_MID_X), to=(TIP_RADIUS, LENGTH)),
    (0, LENGTH),
])
solid = s3d.revolve("RevolvedSolid", profile)
solid = s3d.transform(solid, ry=90)