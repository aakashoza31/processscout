import sand3d as s3d

X_LEFT = -39.47
X_RIGHT = 12.45
Y_AXIS = -17.16
Y_TOP = 37.2
BODY_LENGTH = X_RIGHT - X_LEFT
BODY_RADIUS = Y_TOP - Y_AXIS
BODY_CENTER_X = (X_LEFT + X_RIGHT) / 2
HOLE_DIAMETER = 6.35
HOLE_DEPTH = 2 * (BODY_RADIUS + BODY_RADIUS)
# Measured hole centres in the original sketch plane, rounded to 0.01 mm.
HOLE_POINTS = [(-11.41, -9.00), (-38.02, -9.00), (-27.16, 25.56)]

body = s3d.at(s3d.cylinder("RevolvedBody", 2 * BODY_RADIUS, BODY_LENGTH), x=-BODY_LENGTH / 2, z=BODY_RADIUS, ry=90)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(x - BODY_CENTER_X, y - Y_AXIS) for x, y in HOLE_POINTS])