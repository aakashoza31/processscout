import sand3d as s3d

OUTER_DIAMETER = 30.0
BASE_DEPTH = 28.5
CAP_DEPTH = 3.0
OPENING_WIDTH = 11.45 * 2.0
OPENING_LENGTH = 6.15 * 2.0

TOTAL_HEIGHT = BASE_DEPTH + CAP_DEPTH
body = s3d.extrude("Body", s3d.circle(OUTER_DIAMETER), TOTAL_HEIGHT)
s3d.pocket(body, s3d.rect(OPENING_WIDTH, OPENING_LENGTH), depth=CAP_DEPTH, on=body.face("top"))