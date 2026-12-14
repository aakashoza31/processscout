import sand3d as s3d

OUTER_RADIUS = 11.5
RECESS_RADIUS = 8.5
BASE_THICKNESS = 2.0
RECESS_DEPTH = 3.0
TOTAL_HEIGHT = BASE_THICKNESS + RECESS_DEPTH
SEGMENTS = 96

body = s3d.cylinder("body", OUTER_RADIUS * 2, TOTAL_HEIGHT)
s3d.pocket(body, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=body.face("top"))