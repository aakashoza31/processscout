import sand3d as s3d

X_LEFT = -16.2
X_RIGHT = 19.2
Y_BOTTOM = 13.65
Y_TOP = 41.39
Z_START = 25.4
BODY_DEPTH = 155.07
ROUND_CENTER_X = 11.74
ROUND_CENTER_Y = 26.35
ROUND_RADIUS = 12.7

body_width = X_RIGHT - X_LEFT
body_height = Y_TOP - Y_BOTTOM
body = s3d.box("ParametricBody", body_width, body_height, BODY_DEPTH)
rounding = s3d.at(s3d.cylinder("RoundedExtrusion", ROUND_RADIUS * 2, BODY_DEPTH), x=ROUND_CENTER_X - (X_LEFT + X_RIGHT) / 2, y=ROUND_CENTER_Y - (Y_BOTTOM + Y_TOP) / 2)
s3d.join(body, rounding)