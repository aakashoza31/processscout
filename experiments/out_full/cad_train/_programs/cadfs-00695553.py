import sand3d as s3d

RADIUS = 31.75
DIAMETER = 2 * RADIUS
TOTAL_LENGTH = 1219.2
CUT_DEPTH = 304.8
CUT_OFFSET = 25.4
BAND_HALF_WIDTH = 12.7
BAND_WIDTH = 2 * BAND_HALF_WIDTH

body = s3d.cylinder("Body", DIAMETER, TOTAL_LENGTH)
cutter = s3d.at(s3d.box("CutProfile", DIAMETER, BAND_WIDTH, CUT_DEPTH), z=CUT_OFFSET)
s3d.cut(body, cutter)