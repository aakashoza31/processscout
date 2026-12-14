import sand3d as s3d

WIDTH = 304.8
PROFILE_LEFT = -4.7752
PROFILE_RIGHT = 4.7498
PROFILE_BOTTOM = 14.2748
ARC_LEFT_Y = 18.44
ARC_RIGHT_Y = 18.45
ARC_RADIUS = 19.05

profile = s3d.poly([
    (PROFILE_LEFT, PROFILE_BOTTOM),
    (PROFILE_RIGHT, PROFILE_BOTTOM),
    (PROFILE_RIGHT, ARC_RIGHT_Y),
    s3d.arc(through=(0.0131, -19.05), to=(PROFILE_LEFT, ARC_LEFT_Y)),
])
part = s3d.extrude("ParametricExtrusion", profile, WIDTH)
s3d.transform(part, x=-WIDTH / 2, y=0, z=ARC_RADIUS, rx=90, rz=90)