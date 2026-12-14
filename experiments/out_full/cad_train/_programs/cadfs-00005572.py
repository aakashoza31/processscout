import sand3d as s3d

WIDTH = 70.0
HEIGHT = 66.0
THICKNESS = 12.0
X_MIN = -34.17
Y_MIN = -30.7
FRONT_HOLE_X = 28.45
FRONT_HOLE_Y = 28.56
FRONT_HOLE_RADIUS = 1.5
SIDE_HOLE_Z = 6.0
SIDE_HOLE_Y_LOWER = -24.7
SIDE_HOLE_Y_UPPER = 14.3
SIDE_HOLE_RADIUS = 1.4
SIDE_HOLE_DEPTH = 12.0

part = s3d.box("Part", WIDTH, HEIGHT, THICKNESS)
s3d.hole(part, 2 * FRONT_HOLE_RADIUS, on=(FRONT_HOLE_X - (X_MIN + WIDTH / 2), FRONT_HOLE_Y - (Y_MIN + HEIGHT / 2)))
left = s3d.Frame((-WIDTH / 2, SIDE_HOLE_Y_LOWER - (Y_MIN + HEIGHT / 2), SIDE_HOLE_Z), normal=(1, 0, 0))
left_upper = s3d.Frame((-WIDTH / 2, SIDE_HOLE_Y_UPPER - (Y_MIN + HEIGHT / 2), SIDE_HOLE_Z), normal=(1, 0, 0))
right_lower = s3d.Frame((WIDTH / 2, SIDE_HOLE_Y_LOWER - (Y_MIN + HEIGHT / 2), SIDE_HOLE_Z), normal=(-1, 0, 0))
right_upper = s3d.Frame((WIDTH / 2, SIDE_HOLE_Y_UPPER - (Y_MIN + HEIGHT / 2), SIDE_HOLE_Z), normal=(-1, 0, 0))
s3d.hole(part, 2 * SIDE_HOLE_RADIUS, depth=SIDE_HOLE_DEPTH, on=[left, left_upper, right_lower, right_upper])