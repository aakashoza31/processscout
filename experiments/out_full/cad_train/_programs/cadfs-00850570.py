import sand3d as s3d

OUTER_RADIUS = 50.0
BODY_HEIGHT = 50.8
HALF_HEIGHT = BODY_HEIGHT / 2.0
HOLE_RADIUS = 23.75
HOLE_CENTER_Y = -2.04
FILLET_RADIUS = 3.0

# Recovered sketch outline coordinates, rounded to 0.01 mm and centred in Y.
OUTLINE = [(14.68, -51.06), (-14.68, -51.06), (-39.38, -35.18), (-51.58, -8.47), (-47.40, 20.59), (-28.17, 42.78), (0.00, 51.06), (28.17, 42.78), (47.40, 20.59), (51.58, -8.47), (39.38, -35.18)]

body = s3d.extrude("ParametricBody", s3d.poly(OUTLINE), BODY_HEIGHT)
s3d.pocket(body, s3d.circle(HOLE_RADIUS * 2), depth=HALF_HEIGHT, on=s3d.Frame((0, -3.1, BODY_HEIGHT)))
s3d.fillet(body, FILLET_RADIUS, edges="top")