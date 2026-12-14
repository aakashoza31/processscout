import sand3d as s3d

BODY_WIDTH = 30.0
BODY_DEPTH = 10.0
BODY_HEIGHT = 20.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 10.0
HOLE_X_POSITIONS = (9.6, -9.61)
body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
frames = [s3d.Frame((HOLE_X_POSITIONS[0], 0, 0), normal=(0, 0, -1)), s3d.Frame((HOLE_X_POSITIONS[1], 0, 0), normal=(0, 0, -1))]
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=frames)