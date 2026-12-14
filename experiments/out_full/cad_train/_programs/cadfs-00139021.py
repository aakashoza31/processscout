import sand3d as s3d

OUTER_RADIUS = 10
INNER_RADIUS = 9
BODY_DEPTH = 10
RECESS_DEPTH = 7
FLOOR_HEIGHT = BODY_DEPTH - RECESS_DEPTH
SEGMENT_COUNT = 64

body = s3d.extrude("RecessedCylinder", s3d.circle(OUTER_RADIUS * 2), BODY_DEPTH)
s3d.pocket(body, s3d.circle(INNER_RADIUS * 2), depth=RECESS_DEPTH, on=body.face("top"))