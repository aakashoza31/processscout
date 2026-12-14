import sand3d as s3d

OUTER_WIDTH = 36.25
OUTER_HEIGHT = 20.75
DEPTH = 65.0
OPENING_WIDTH = 30.25
OPENING_HEIGHT = 14.75
OPENING_RADIUS = 5.0
CUTTER_MARGIN = 1.0

plate = s3d.box("RoundedOpeningSolid", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
cutter = s3d.extrude("OpeningCutter", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT, r=OPENING_RADIUS), DEPTH + 2 * CUTTER_MARGIN)
cutter = s3d.at(cutter, z=-CUTTER_MARGIN)
s3d.cut(plate, cutter)
