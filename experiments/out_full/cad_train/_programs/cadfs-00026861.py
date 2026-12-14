import sand3d as s3d

X_LEFT = -78.06
X_RIGHT = 9.85
Y_BOTTOM = 13.71
Y_TOP = 18.79
EXTRUSION_DEPTH = 4.826
ARC_CENTER_X = 9.85
ARC_CENTER_Y = 16.25
ARC_MID_X = 7.23
ARC_RADIUS = ARC_CENTER_X - ARC_MID_X

X_SHIFT = -(X_LEFT + ARC_CENTER_X) / 2
Y_SHIFT = -(Y_BOTTOM + Y_TOP) / 2
profile = s3d.poly([
    (X_LEFT + X_SHIFT, Y_BOTTOM + Y_SHIFT),
    (X_LEFT + X_SHIFT, Y_TOP + Y_SHIFT),
    (9.21 + X_SHIFT, Y_TOP + Y_SHIFT),
    s3d.arc(center=(ARC_CENTER_X + X_SHIFT, ARC_CENTER_Y + Y_SHIFT), r=ARC_RADIUS, start=104.2, end=-104.2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)