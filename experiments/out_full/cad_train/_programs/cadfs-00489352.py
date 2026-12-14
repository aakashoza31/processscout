import sand3d as s3d

HALF_WIDTH = 38.22
HALF_DEPTH = 36.7
HEIGHT = 64.77
NOTCH_RADIUS = 18.1
NOTCH_DEPTH = 25.4
RELIEF_DEPTH = 33.02
RELIEF_START_HEIGHT = 19.84
RELIEF_MID_X = 17.86
RELIEF_MID_HEIGHT = 9.41
RELIEF_END_X = 38.22
RELIEF_END_HEIGHT = 5.78

body = s3d.box("Body", 2 * HALF_WIDTH, 2 * HALF_DEPTH, HEIGHT)
s3d.hole(body, 2 * NOTCH_RADIUS, depth=HEIGHT + 2 * NOTCH_DEPTH, on=(0, HALF_DEPTH))
relief = s3d.poly([(0, 0), (RELIEF_END_X, 0), (RELIEF_END_X, RELIEF_END_HEIGHT), s3d.arc(through=(RELIEF_MID_X, RELIEF_MID_HEIGHT), to=(0, RELIEF_START_HEIGHT))])
side = s3d.Frame((-HALF_WIDTH - 1, -HALF_DEPTH, 0), normal=(1, 0, 0), up=(0, 0, 1))
cutter = s3d.extrude("Side relief cutter", relief, RELIEF_DEPTH, on=side)
s3d.cut(body, cutter)