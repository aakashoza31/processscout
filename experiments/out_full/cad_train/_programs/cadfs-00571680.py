import sand3d as s3d

BODY_WIDTH = 127.0
BODY_HEIGHT = 76.2
BODY_DEPTH = 76.2
TROUGH_RADIUS = 25.28
TROUGH_CENTER_X = -43.92
NOTCH_X0 = -38.16
NOTCH_X1 = 39.19
NOTCH_Y0 = -37.92
NOTCH_Y1 = -11.5
NOTCH_HEIGHT = 88.138

body = s3d.box("Part", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
trough = s3d.cylinder("Longitudinal trough tool", 2 * TROUGH_RADIUS, BODY_DEPTH)
trough = s3d.at(trough, x=TROUGH_CENTER_X, y=BODY_HEIGHT / 2, z=0)
s3d.cut(body, trough)
notch = s3d.box("Lower relief tool", NOTCH_X1 - NOTCH_X0, NOTCH_Y1 - NOTCH_Y0, NOTCH_HEIGHT)
notch = s3d.at(notch, x=(NOTCH_X0 + NOTCH_X1) / 2, y=(NOTCH_Y0 + NOTCH_Y1) / 2, z=0)
s3d.cut(body, notch)