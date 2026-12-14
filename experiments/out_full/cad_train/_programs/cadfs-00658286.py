import sand3d as s3d

OUTER_WIDTH = 21.0
OUTER_DEPTH = 18.0
BODY_HEIGHT = 5.0
OUTER_CORNER_RADIUS = 3.0
OPENING_WIDTH = 11.0
OPENING_DEPTH = 8.0
OPENING_CORNER_RADIUS = 2.0
SPLIT_WIDTH = 1.0
UNDERSIDE_WIDTH = 17.0
UNDERSIDE_DEPTH = 14.0
UNDERSIDE_RECESS = 2.0
SEGMENT_COUNT = 32

body = s3d.extrude("Body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=OUTER_CORNER_RADIUS), BODY_HEIGHT)
opening = s3d.at(s3d.extrude("Opening tool", s3d.rect(OPENING_WIDTH, OPENING_DEPTH, r=OPENING_CORNER_RADIUS), BODY_HEIGHT + 2.0), z=-1.0)
body = s3d.cut(body, opening)
split_length = (OUTER_WIDTH - OPENING_WIDTH) / 2.0
split_center_x = -(OUTER_WIDTH + OPENING_WIDTH) / 4.0
split = s3d.at(s3d.box("Split tool", split_length, SPLIT_WIDTH, BODY_HEIGHT + 2.0), x=split_center_x, z=-1.0)
body = s3d.cut(body, split)
underside = s3d.at(s3d.box("Underside recess tool", UNDERSIDE_WIDTH, UNDERSIDE_DEPTH, UNDERSIDE_RECESS + 1.0), z=-1.0)
body = s3d.cut(body, underside)