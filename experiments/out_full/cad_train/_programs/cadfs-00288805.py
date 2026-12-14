import sand3d as s3d

WIDTH = 380.0
HEIGHT = 503.0
THICKNESS = 3.0
CORNER_RADIUS = 100.0
LARGE_HOLE_RADIUS = 40.5
SMALL_HOLE_DIAMETER = 9.0
SMALL_HOLE_X = 48.5
SMALL_HOLE_Y_START = -76.0
SMALL_HOLE_SPACING = 87.75
SMALL_HOLE_COUNT = 5

plate = s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, LARGE_HOLE_RADIUS * 2, on=[(0, 131.5), (0, 44.0), (0, -44.0), (0, -131.5)])
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 + SMALL_HOLE_SPACING / 2))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - SMALL_HOLE_SPACING))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - 2 * SMALL_HOLE_SPACING))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - 3 * SMALL_HOLE_SPACING))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - SMALL_HOLE_SPACING / 2))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - 1.5 * SMALL_HOLE_SPACING))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - 2.5 * SMALL_HOLE_SPACING))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * SMALL_HOLE_X).move(y=HEIGHT / 2 - 76.0 - 3.5 * SMALL_HOLE_SPACING))