import sand3d as s3d

X_LEFT = 7.75
X_RIGHT = 30.77
Y_BOTTOM = 10.19
Y_TOP = 15.33
HEIGHT = 12.7
CORNER_RADIUS = 2.54
HOLE_1_X = 11.88
HOLE_1_R = 1.5875
HOLE_2_X = 17.4
HOLE_2_R = 1.39
HOLE_3_X = 22.52
HOLE_3_R = 1.19
HOLE_4_X = 27.24
HOLE_4_R = 0.992

BODY_WIDTH = X_RIGHT - X_LEFT
BODY_DEPTH = Y_TOP - Y_BOTTOM
BODY_CENTER_X = (X_LEFT + X_RIGHT) / 2
BODY_CENTER_Y = (Y_BOTTOM + Y_TOP) / 2

body = s3d.extrude("Body", s3d.rect(BODY_WIDTH, BODY_DEPTH, r=CORNER_RADIUS), HEIGHT)

def cut_hex(ob, x, radius):
    tool = s3d.extrude("Hex cutter", s3d.polygon(6, 2 * radius), HEIGHT + 2)
    tool = s3d.at(tool, x=x - BODY_CENTER_X, y=0, z=-1, rz=30)
    return s3d.cut(ob, tool)

body = cut_hex(body, HOLE_1_X, HOLE_1_R)
body = cut_hex(body, HOLE_2_X, HOLE_2_R)
body = cut_hex(body, HOLE_3_X, HOLE_3_R)
body = cut_hex(body, HOLE_4_X, HOLE_4_R)
