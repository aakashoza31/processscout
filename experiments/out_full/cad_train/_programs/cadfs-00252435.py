import sand3d as s3d

X_MIN = -18.29
X_MAX = 21.46
Y_MIN = -30.6
Y_MAX = 74.64
DEPTH = 25
WALL = 2.5
FILLET_RADIUS = 15

WIDTH = X_MAX - X_MIN
LENGTH = Y_MAX - Y_MIN
CENTER_X = (X_MIN + X_MAX) / 2
CENTER_Y = (Y_MIN + Y_MAX) / 2
LEFT = X_MIN - CENTER_X
RIGHT = X_MAX - CENTER_X
FRONT = Y_MIN - CENTER_Y
BACK = Y_MAX - CENTER_Y
ARC_X = LEFT + FILLET_RADIUS

outline = s3d.poly([
    (ARC_X, FRONT),
    (RIGHT, FRONT),
    (RIGHT, BACK),
    (ARC_X, BACK),
    s3d.arc(center=(ARC_X, BACK - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    s3d.arc(center=(ARC_X, FRONT + FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
])
outer = s3d.extrude("OuterShell", outline, DEPTH)
cutter = s3d.at(s3d.box("Interior", WIDTH, LENGTH - 2 * WALL, DEPTH - 2 * WALL), x=-WALL, z=WALL)
s3d.cut(outer, cutter)