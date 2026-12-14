import sand3d as s3d

X_LEFT = -76.38
X_STEP_3 = -55.57
X_STEP_2 = -36.09
X_STEP_1 = -17.38
X_RIGHT = 0.0
HEIGHT_1 = 11.08
HEIGHT_2 = 24.44
HEIGHT_3 = 39.53
HEIGHT_4 = 56.33
EXTRUSION_DEPTH = 76.2

PROFILE = [
    (X_LEFT, 0),
    (X_LEFT, HEIGHT_4),
    (X_STEP_3, HEIGHT_4),
    (X_STEP_3, HEIGHT_3),
    (X_STEP_2, HEIGHT_3),
    (X_STEP_2, HEIGHT_2),
    (X_STEP_1, HEIGHT_2),
    (X_STEP_1, HEIGHT_1),
    (X_RIGHT, HEIGHT_1),
    (X_RIGHT, 0),
]

stair = s3d.extrude("StairExtrusion", s3d.poly(PROFILE), EXTRUSION_DEPTH, both=True)
stair = s3d.at(stair, x=(X_LEFT + X_RIGHT) / 2)