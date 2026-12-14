import sand3d as s3d

OUTER_WIDTH = 50.8
OUTER_HEIGHT = 39.37
OUTER_DEPTH = 11.176
OPENING_WIDTH = 35.56
OPENING_DEPTH = 8.89
OPENING_CUT_DEPTH = 39.37
EDGE_RADIUS = 0.762

body = s3d.extrude("Body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), OUTER_HEIGHT)
s3d.fillet(body, EDGE_RADIUS, edges="all")
cutter = s3d.at(s3d.extrude("Opening cutter", s3d.rect(OPENING_WIDTH, OPENING_DEPTH), OPENING_CUT_DEPTH), z=OUTER_HEIGHT - OPENING_CUT_DEPTH)
s3d.cut(body, cutter)