import sand3d as s3d

X_LEFT = -23.42
X_INNER_LEFT = -4.01
X_INNER_RIGHT = 7.96
X_RIGHT = 27.38
Y_BOTTOM = 0
Y_NOTCH = 76.2
Y_TOP = 152.4
EXTRUSION_DEPTH = 11.938
X_CENTER = (X_LEFT + X_RIGHT) / 2
Y_CENTER = (Y_BOTTOM + Y_TOP) / 2

# Concave U-shaped outline, shifted so its bounding box is centred on the origin.
PROFILE = [
    (X_LEFT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_INNER_LEFT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_INNER_LEFT - X_CENTER, Y_NOTCH - Y_CENTER),
    (X_INNER_RIGHT - X_CENTER, Y_NOTCH - Y_CENTER),
    (X_INNER_RIGHT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_RIGHT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_RIGHT - X_CENTER, Y_TOP - Y_CENTER),
    (X_LEFT - X_CENTER, Y_TOP - Y_CENTER),
]

s3d.extrude("ProfileExtrusion", s3d.poly(PROFILE), EXTRUSION_DEPTH)