import sand3d as s3d

X_LEFT = -57.89
X_INNER = -51.54
X_RIGHT = 202.46
Y_BOTTOM = -29.53
Y_STEP = 2.22
Y_TOP = 8.57
DEPTH = 88.9
HOLE_RADIUS = 3.175
HOLE_DEPTH = 25.4

X_CENTRE = (X_LEFT + X_RIGHT) / 2
Y_CENTRE = (Y_BOTTOM + Y_TOP) / 2
body = s3d.extrude("Bracket", s3d.poly([
    (X_LEFT - X_CENTRE, Y_BOTTOM - Y_CENTRE),
    (X_INNER - X_CENTRE, Y_BOTTOM - Y_CENTRE),
    (X_INNER - X_CENTRE, Y_STEP - Y_CENTRE),
    (X_RIGHT - X_CENTRE, Y_STEP - Y_CENTRE),
    (X_RIGHT - X_CENTRE, Y_TOP - Y_CENTRE),
    (X_LEFT - X_CENTRE, Y_TOP - Y_CENTRE),
]), DEPTH)

top_holes = s3d.Frame(
    (153.26 - X_CENTRE, Y_TOP - Y_CENTRE, 56.0197),
    normal=(0, -1, 0), up=(0, 0, 1),
)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH,
         on=s3d.grid(2, 2, 66.7004, 14.3002, on=top_holes))

side_holes = s3d.Frame(
    (X_LEFT - X_CENTRE, -16.83 - Y_CENTRE, 44.45),
    normal=(1, 0, 0), up=(0, 0, 1),
)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH,
         on=s3d.grid(1, 2, 0, 63.5, on=side_holes))