import sand3d as s3d
X_LEFT = -115
X_STEP_1 = -111
X_STEP_2 = -107.5
X_STEP_3 = -96
X_STEP_4 = -74
X_STEP_5 = -40
X_STEP_6 = 0
X_RIGHT = 15
R_LEFT_NECK = 4
R_FLARE_START = 7.5
R_FLARE = 18
R_FLARE_END = 10.5
R_MIDDLE = 9
R_SHOULDER = 7
R_RIGHT_NECK = 3
part = s3d.revolve("RevolvedPart", [
    (0, 0),
    (R_LEFT_NECK, 0),
    (R_FLARE_START, X_STEP_1 - X_LEFT),
    (R_FLARE, X_STEP_1 - X_LEFT),
    (R_FLARE, X_STEP_2 - X_LEFT),
    (R_FLARE_END, X_STEP_3 - X_LEFT),
    (R_FLARE_END, X_STEP_4 - X_LEFT),
    (R_MIDDLE, X_STEP_4 - X_LEFT),
    (R_MIDDLE, X_STEP_5 - X_LEFT),
    (R_SHOULDER, X_STEP_5 - X_LEFT),
    (R_SHOULDER, X_STEP_6 - X_LEFT),
    (R_RIGHT_NECK, X_STEP_6 - X_LEFT),
    (R_RIGHT_NECK, X_RIGHT - X_LEFT),
    (0, X_RIGHT - X_LEFT),
])
part = s3d.transform(part, x=-(X_RIGHT - X_LEFT) / 2, z=R_FLARE, ry=90)