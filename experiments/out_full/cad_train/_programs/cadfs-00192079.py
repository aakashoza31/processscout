import sand3d as s3d

HALF_WIDTH = 3.65
HALF_LENGTH = 7
BODY_HEIGHT = 12
NOTCH_INNER_OFFSET = 5.5
NOTCH_HEIGHT = 5
CUT_DEPTH = 25

body_width = 2 * HALF_WIDTH
body_length = 2 * HALF_LENGTH
notch_width = HALF_LENGTH - NOTCH_INNER_OFFSET
body = s3d.box("Body", body_width, body_length, BODY_HEIGHT)
cutter = s3d.box("NotchCutter", CUT_DEPTH, notch_width, NOTCH_HEIGHT)
cutters = s3d.at(cutter, on=[s3d.Frame((0, -(HALF_LENGTH + NOTCH_INNER_OFFSET) / 2, 0)), s3d.Frame((0, (HALF_LENGTH + NOTCH_INNER_OFFSET) / 2, 0))])
s3d.cut(body, cutters)
