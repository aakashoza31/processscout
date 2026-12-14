import sand3d as s3d

BODY_RADIUS = 8
BODY_DEPTH = 150
CUT_RADIUS = 4
CUT_CENTER_HEIGHT = 15
CUT_HALF_DEPTH = 25
CUT_DEPTH = 2 * CUT_HALF_DEPTH
SEGMENT_COUNT = 96

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_DEPTH)
s3d.hole(body, 2 * CUT_RADIUS, on=s3d.Frame((0, 0, CUT_CENTER_HEIGHT), normal=(1, 0, 0)), depth=CUT_DEPTH)
