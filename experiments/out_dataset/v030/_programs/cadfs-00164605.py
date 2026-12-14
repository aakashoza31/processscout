import sand3d as s3d

BASE_WIDTH = 24.0
BASE_DEPTH = 24.0
BASE_HEIGHT = 17.5
CHANNEL_HALF_WIDTH = 7.5
CHANNEL_CENTER_HEIGHT = 10.5
CHANNEL_RADIUS = CHANNEL_HALF_WIDTH
CHANNEL_CUT_DEPTH = 25.0
HOLE_DIAMETER = 3.4
HOLE_X = -9.5
HOLE_Y = -9.5

part = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("upper channel cutter", 2 * CHANNEL_HALF_WIDTH, CHANNEL_CUT_DEPTH, BASE_HEIGHT - CHANNEL_CENTER_HEIGHT), z=CHANNEL_CENTER_HEIGHT)
s3d.cut(part, upper)
round_profile = s3d.circle(2 * CHANNEL_RADIUS)
round_cutter = s3d.extrude("round channel cutter", round_profile, CHANNEL_CUT_DEPTH, both=True)
round_cutter = s3d.at(round_cutter, rx=90, z=CHANNEL_CENTER_HEIGHT)
s3d.cut(part, round_cutter)
s3d.hole(part, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))