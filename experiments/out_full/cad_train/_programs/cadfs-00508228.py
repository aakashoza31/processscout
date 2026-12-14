import sand3d as s3d

X_LEFT = -3.54
X_INNER_STEP = 1.69
X_ARC_LEFT = 3.42
X_ARC_CENTER = 4.26
X_ARC_RIGHT = 5.1
X_OUTER_LEFT = -2.9
R_INNER = 19.6342
R_STEP = 18.7706
R_ARC = 0.8382
R_OUTER_LOW = 20.76
R_OUTER_HIGH = 22.4536
R_OUTER_LEFT_LOW = 21.35

profile = s3d.poly([
    (R_INNER, X_LEFT),
    (R_INNER, X_INNER_STEP),
    (R_STEP, X_INNER_STEP),
    (R_STEP, X_ARC_LEFT),
    s3d.arc(center=(R_STEP, X_ARC_CENTER), r=R_ARC, start=270, end=90),
    (R_STEP, X_ARC_RIGHT),
    (R_OUTER_LOW, X_ARC_RIGHT),
    (R_OUTER_HIGH, X_ARC_LEFT),
    (R_OUTER_HIGH, X_OUTER_LEFT),
    (R_OUTER_LEFT_LOW, X_LEFT),
])
part = s3d.revolve("RevolvedPart", profile)
part = s3d.at(part, ry=90, x=-(X_LEFT + X_ARC_RIGHT) / 2)