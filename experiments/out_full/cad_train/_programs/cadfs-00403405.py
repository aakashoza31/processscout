import sand3d as s3d

SQUARE_SIDE = 5.0
OUTER_RADIUS = 3.875
DEPTH = 16.0

body = s3d.extrude("CircularBody", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.pocket(body, s3d.rect(SQUARE_SIDE, SQUARE_SIDE), depth=DEPTH + 2.0)