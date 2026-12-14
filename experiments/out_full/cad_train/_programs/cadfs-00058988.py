import sand3d as s3d

LENGTH = 100.0
WIDTH = 50.0
HEIGHT = 20.0
WALL = 3.0
HOLE_RADIUS = 3.5
SMALL_HOLE_RADIUS = 1.0
SMALL_HOLE_CIRCLE_RADIUS = 7.0
HOLE_COUNT = 6
SLOT_LENGTH = 10.0
SLOT_WIDTH = 27.0
SLOT_X = 28.0
RAMP_WIDTH = 20.0
RAMP_INNER_X = 33.0
RAMP_OUTER_X = 50.0
RAMP_PEAK_HEIGHT = 23.0

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
cavity = s3d.box("Underside cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT - WALL)
s3d.cut(body, cavity)
s3d.hole(body, 2 * HOLE_RADIUS)
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=s3d.ring(HOLE_COUNT, SMALL_HOLE_CIRCLE_RADIUS))
slots = s3d.at(s3d.box("Rectangular slot", SLOT_LENGTH, SLOT_WIDTH, HEIGHT + 2), on=s3d.grid(2, 1, 2 * SLOT_X))
s3d.cut(body, slots)
right_ramp = s3d.extrude("Right raised ramp", s3d.poly([(RAMP_INNER_X, 0), (RAMP_INNER_X, 1.0), (43.83, 2.0), (RAMP_OUTER_X, RAMP_PEAK_HEIGHT - HEIGHT), (RAMP_OUTER_X, 0)]), RAMP_WIDTH)
right_ramp = s3d.at(right_ramp, y=RAMP_WIDTH / 2, z=HEIGHT, rx=90)
left_ramp = s3d.extrude("Left raised ramp", s3d.poly([(-RAMP_OUTER_X, 0), (-RAMP_OUTER_X, RAMP_PEAK_HEIGHT - HEIGHT), (-43.65, 0.819), (-RAMP_INNER_X, 0)]), RAMP_WIDTH)
left_ramp = s3d.at(left_ramp, y=RAMP_WIDTH / 2, z=HEIGHT, rx=90)
s3d.join(body, right_ramp, left_ramp)