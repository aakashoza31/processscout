import sand3d as s3d

BODY_RADIUS = 18.0
BODY_HEIGHT = 50.0
NOTCH_RADIUS = 3.175
THROUGH_DEPTH = 25.4
SEGMENT_COUNT = 96

body = s3d.extrude("Body", s3d.circle(BODY_RADIUS * 2), BODY_HEIGHT)
s3d.hole(body, NOTCH_RADIUS * 2, depth=THROUGH_DEPTH, on=s3d.Frame((0, THROUGH_DEPTH / 2, 0), normal=(0, 1, 0)))