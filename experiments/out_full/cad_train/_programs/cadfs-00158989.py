import sand3d as s3d

OUTER_RADIUS = 9.525
BODY_DEPTH = 25.4
SQUARE_HALF_SIDE = 4.7625
SQUARE_SIDE = 2 * SQUARE_HALF_SIDE

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.pocket(body, s3d.rect(SQUARE_SIDE, SQUARE_SIDE), depth=BODY_DEPTH, on=body.face("top"))
