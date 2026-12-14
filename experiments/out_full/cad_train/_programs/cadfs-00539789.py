import sand3d as s3d

HALF_LENGTH = 63
HALF_WIDTH = 9.52
BODY_LENGTH = 2 * HALF_LENGTH
BODY_WIDTH = 2 * HALF_WIDTH
BODY_THICKNESS = 9.5
LARGE_HOLE_RADIUS = 8.02
SIDE_HOLE_RADIUS = 1.5
SIDE_HOLE_HEIGHT = 4
SIDE_HOLE_DEPTH = 5

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=[(-29, 0), (31, 0)])
left_end = s3d.Frame((-HALF_LENGTH, 0, SIDE_HOLE_HEIGHT), normal=(1, 0, 0))
right_end = s3d.Frame((HALF_LENGTH, 0, SIDE_HOLE_HEIGHT), normal=(-1, 0, 0))
s3d.hole(body, 2 * SIDE_HOLE_RADIUS, depth=SIDE_HOLE_DEPTH, on=[left_end, right_end])