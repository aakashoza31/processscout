import sand3d as s3d

X_LEFT = -40.41
X_RIGHT = 42.43
X_STEP_LEFT = -30.21
X_STEP_RIGHT = 32.27
Y_TOP = 0
Y_RAISED = 1.778
Y_BOTTOM = -61.722
EXTRUSION_DEPTH = 5.08

profile = [
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - Y_BOTTOM),
    (X_STEP_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - Y_BOTTOM),
    (X_STEP_LEFT - (X_LEFT + X_RIGHT) / 2, Y_RAISED - Y_BOTTOM),
    (X_STEP_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_RAISED - Y_BOTTOM),
    (X_STEP_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - Y_BOTTOM),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - Y_BOTTOM),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, 0),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, 0),
]
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)