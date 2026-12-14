import sand3d as s3d

RADIUS = 2
BODY_HEIGHT = 15
CUT_DEPTH = 10
CUT_Y = -1
HALF_CHORD = 1.73
CUTTER_MARGIN = RADIUS * 2

body = s3d.cylinder("Body", 2 * RADIUS, BODY_HEIGHT)
cutter = s3d.at(s3d.box("Cutter", 2 * (HALF_CHORD + CUTTER_MARGIN), CUTTER_MARGIN, CUT_DEPTH), y=CUT_Y - CUTTER_MARGIN / 2)
s3d.cut(body, cutter)