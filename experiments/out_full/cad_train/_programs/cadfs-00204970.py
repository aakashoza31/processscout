import sand3d as s3d

X_RIGHT = 95.28
X_LEFT = -107.92
HEIGHT = 50.8
LENGTH = 203.454
WALL = 2.54
NOTCH_X0 = 78.14
NOTCH_X1 = 84.49
NOTCH_HEIGHT = 25.4
NOTCH_DEPTH = 25.4
KEY_CENTER_X = 2.51
KEY_CENTER_Y = 13.335
KEY_RADIUS = 2.38
KEY_X0 = 0.128
KEY_X1 = 4.89

X_SHIFT = -(X_LEFT + X_RIGHT) / 2
Y_SHIFT = -HEIGHT / 2
body = s3d.extrude("body", s3d.poly([(X_LEFT + X_SHIFT, Y_SHIFT), (X_RIGHT + X_SHIFT, Y_SHIFT), (X_RIGHT + X_SHIFT, HEIGHT + Y_SHIFT)]), LENGTH)
notch = s3d.at(s3d.box("end_notch", NOTCH_X1 - NOTCH_X0, NOTCH_HEIGHT, NOTCH_DEPTH), x=(NOTCH_X0 + NOTCH_X1) / 2 + X_SHIFT, y=Y_SHIFT + NOTCH_HEIGHT / 2)
s3d.cut(body, notch)
key_rect = s3d.at(s3d.box("key_rectangular_cut", KEY_X1 - KEY_X0, KEY_CENTER_Y, NOTCH_DEPTH), x=(KEY_X0 + KEY_X1) / 2 + X_SHIFT, y=Y_SHIFT + KEY_CENTER_Y / 2)
s3d.cut(body, key_rect)
key_round = s3d.at(s3d.cylinder("key_round_cut", KEY_RADIUS * 2, NOTCH_DEPTH), x=KEY_CENTER_X + X_SHIFT, y=KEY_CENTER_Y + Y_SHIFT)
s3d.cut(body, key_round)