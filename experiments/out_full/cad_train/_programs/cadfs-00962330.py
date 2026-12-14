import sand3d as s3d

X_LEFT = -34.35
X_INNER_LEFT = -32.09
X_MID_LEFT = -8.8
X_MID_RIGHT = 16.99
X_RIGHT = 26.13
Y_LEFT = 0.0
Y_SHOULDER = 2.0
Y_MID = 7.38
Y_RIGHT = 8.51
Y_RIGHT_BASE = 2.62
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 30.0
FILLET_RADIUS = 5.0

profile = s3d.poly([
    (X_LEFT, Y_LEFT),
    (X_INNER_LEFT, Y_SHOULDER),
    (X_MID_LEFT, Y_MID),
    (X_MID_RIGHT, Y_RIGHT),
    (X_RIGHT, Y_RIGHT_BASE),
    (X_RIGHT, 0.0),
    (X_RIGHT, -Y_RIGHT_BASE),
    (X_MID_RIGHT, -Y_RIGHT),
    (X_MID_LEFT, -Y_MID),
    (X_INNER_LEFT, -Y_SHOULDER),
])
profile = s3d.at(s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH), x=(X_LEFT + X_RIGHT) / 2, z=EXTRUSION_OFFSET)
s3d.fillet(profile, FILLET_RADIUS, edges="top bottom")