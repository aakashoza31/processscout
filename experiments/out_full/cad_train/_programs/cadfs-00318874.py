import sand3d as s3d

X_LEFT = -14.71
X_SHOULDER = -10.86
X_INNER_ARC = -12.45
X_RIGHT = -1.84
Y_OUTER = 4.51
Y_STEP = 3.01
Y_RIGHT_OUTER = 1.88
Y_INNER = 1.0
Y_ARC_MID = 2.03
Y_ARC_LEFT = 2.51

profile = s3d.poly([
    (Y_OUTER, 0),
    (Y_OUTER, X_SHOULDER - X_LEFT),
    (Y_STEP, X_SHOULDER - X_LEFT),
    (Y_RIGHT_OUTER, X_RIGHT - X_LEFT),
    (Y_INNER, X_RIGHT - X_LEFT),
    (Y_INNER, X_INNER_ARC - X_LEFT),
    s3d.arc(through=(Y_ARC_MID, 0), to=(Y_ARC_LEFT, 0)),
])
part = s3d.revolve("RevolvedPart", profile)
s3d.transform(part, x=-(X_RIGHT - X_LEFT) / 2, z=Y_OUTER, ry=90)