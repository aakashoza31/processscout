import sand3d as s3d

LENGTH = 150
BASE_WIDTH = 8
BASE_DEPTH = 6.35
UPPER_Y_MIN = -4
UPPER_Y_MAX = 12
UPPER_WIDTH = UPPER_Y_MAX - UPPER_Y_MIN
UPPER_DEPTH = 3.175
LOWER_Y_MIN = -14.4
LOWER_Y_MAX = 6.4
LOWER_WIDTH = LOWER_Y_MAX - LOWER_Y_MIN
LOWER_DEPTH = 3.175
HOLE_RADIUS = 1.5
HOLE_FIRST_X = 12
HOLE_SPACING = 21
HOLE_COUNT = 7
HOLE_Y = 4

base = s3d.at(s3d.extrude("rail", s3d.rect(LENGTH, BASE_WIDTH), BASE_DEPTH), y=BASE_WIDTH / 2 - 1.2, z=LOWER_DEPTH)
upper = s3d.at(s3d.extrude("upper rail", s3d.rect(LENGTH, UPPER_WIDTH), UPPER_DEPTH), y=(UPPER_Y_MIN + UPPER_Y_MAX) / 2 - 1.2, z=BASE_DEPTH + LOWER_DEPTH)
lower = s3d.at(s3d.extrude("lower rail", s3d.rect(LENGTH, LOWER_WIDTH), LOWER_DEPTH), y=(LOWER_Y_MIN + LOWER_Y_MAX) / 2 - 1.2)
s3d.join(base, upper, lower)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_FIRST_X - LENGTH / 2, y=HOLE_Y - 1.2))