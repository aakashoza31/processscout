import sand3d as s3d

X_LEFT = -4.39
X_RIGHT = 41.61
Y_BOTTOM = -2.74
Y_TOP = 20.26
BASE_Z = 19.5
TOP_Z = 27.0
TOP_HOLE_RADIUS = 0.5
SIDE_HOLE_RADIUS = 0.75
SIDE_HOLE_CENTER_Y = 8.76
SIDE_HOLE_CENTER_Z = 23.35
TOP_HOLE_FIRST_X = 0.106
TOP_HOLE_SPACING = 8.0
TOP_HOLE_COUNT = 5

LENGTH = X_RIGHT - X_LEFT
WIDTH = Y_TOP - Y_BOTTOM
HEIGHT = TOP_Z - BASE_Z
CENTER_X = (X_LEFT + X_RIGHT) / 2
CENTER_Y = (Y_BOTTOM + Y_TOP) / 2
part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.hole(part, 2 * TOP_HOLE_RADIUS, depth=HEIGHT + 2.0,
         on=s3d.grid(TOP_HOLE_COUNT, 1, TOP_HOLE_SPACING).move(
             x=TOP_HOLE_FIRST_X + 2 * TOP_HOLE_SPACING - CENTER_X,
             y=SIDE_HOLE_CENTER_Y - CENTER_Y))
s3d.hole(part, 2 * SIDE_HOLE_RADIUS, depth=LENGTH + 2.0,
         on=s3d.Frame((0, 0, SIDE_HOLE_CENTER_Z - BASE_Z),
                      normal=(1, 0, 0), up=(0, 0, 1)).move(
                          y=SIDE_HOLE_CENTER_Y - CENTER_Y))