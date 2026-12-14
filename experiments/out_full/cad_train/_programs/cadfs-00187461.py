import sand3d as s3d

OUTER_RADIUS = 9.525
INNER_RADIUS = 4.7625
BODY_DEPTH = 25.4
SQUARE_RECESS_DEPTH = 12.0142

body = s3d.cylinder("ParametricBody", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.hole(body, 2 * INNER_RADIUS)
s3d.pocket(body, s3d.rect(2 * INNER_RADIUS, 2 * INNER_RADIUS), depth=SQUARE_RECESS_DEPTH, on=body.face("bottom"))