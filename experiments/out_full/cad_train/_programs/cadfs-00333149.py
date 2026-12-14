import sand3d as s3d

X_LEFT = -43.51
X_RIGHT = 45.39
Y_TOP = 29.38
Y_BOTTOM = -34.12
DEPTH = 25.4
NOTCH_STEP = 25.4
NOTCH_DROP = 38.1

x_notch_left = X_LEFT + NOTCH_STEP
x_notch_right = x_notch_left + NOTCH_STEP
y_notch_bottom = Y_TOP - NOTCH_DROP
width = X_RIGHT - X_LEFT
height = Y_TOP - Y_BOTTOM

profile = s3d.poly([
    (-width / 2, -height / 2),
    (width / 2, -height / 2),
    (width / 2, height / 2),
    (x_notch_right - (X_LEFT + X_RIGHT) / 2, height / 2),
    (x_notch_right - (X_LEFT + X_RIGHT) / 2, y_notch_bottom - (Y_TOP + Y_BOTTOM) / 2),
    (x_notch_left - (X_LEFT + X_RIGHT) / 2, height / 2),
    (-width / 2, height / 2),
])
part = s3d.extrude("Mesh", profile, DEPTH)