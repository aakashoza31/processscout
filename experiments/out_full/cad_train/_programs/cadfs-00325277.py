import sand3d as s3d

STEP = 6.35
WIDTH = 63.5
HEIGHT = 82.55
NOTCH_X = 6.28
THICKNESS = 6.35
HOLE_RADIUS = 13.335
HOLE_X = 31.75
HOLE_Y = 57.15
X0 = 0
X1 = 28.575
X2 = 34.925
X3 = 57.15
Y1 = 12.7
Y2 = 25.4
Y3 = 63.5
Y4 = 76.2

# The outline is the original stepped perimeter, with its bounding-box midpoint subtracted.
PROFILE_POINTS = [
    (-WIDTH / 2, -HEIGHT / 2), (STEP - WIDTH / 2, -HEIGHT / 2), (STEP - WIDTH / 2, STEP - HEIGHT / 2), (X1 - WIDTH / 2, STEP - HEIGHT / 2),
    (X1 - WIDTH / 2, -HEIGHT / 2), (X2 - WIDTH / 2, -HEIGHT / 2), (X2 - WIDTH / 2, STEP - HEIGHT / 2), (X3 - WIDTH / 2, STEP - HEIGHT / 2),
    (X3 - WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, Y1 - HEIGHT / 2), (X3 - WIDTH / 2, Y1 - HEIGHT / 2),
    (X3 - WIDTH / 2, Y2 - HEIGHT / 2), (WIDTH / 2, Y2 - HEIGHT / 2), (WIDTH / 2, Y3 - HEIGHT / 2), (X3 - WIDTH / 2, Y3 - HEIGHT / 2),
    (X3 - WIDTH / 2, Y4 - HEIGHT / 2), (WIDTH / 2, Y4 - HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, Y4 - HEIGHT / 2), (STEP - WIDTH / 2, Y4 - HEIGHT / 2), (STEP - WIDTH / 2, Y3 - HEIGHT / 2), (-WIDTH / 2, Y3 - HEIGHT / 2),
    (-WIDTH / 2, Y2 - HEIGHT / 2), (NOTCH_X - WIDTH / 2, Y2 - HEIGHT / 2), (NOTCH_X - WIDTH / 2, Y1 - HEIGHT / 2), (-WIDTH / 2, Y1 - HEIGHT / 2),
]

part = s3d.extrude("Profile", s3d.poly(PROFILE_POINTS), THICKNESS)
s3d.hole(part, 2 * HOLE_RADIUS, on=(HOLE_X - WIDTH / 2, HOLE_Y - HEIGHT / 2))