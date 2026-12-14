import sand3d as s3d

BODY_LENGTH = 120.0
BODY_WIDTH = 35.0
BODY_DEPTH = 15.0
CORNER_RADIUS = 5.0
HOLE_RADIUS = 10.0
HOLE_X = -45.0
EMBOSS_DEPTH = 2.0

body = s3d.extrude("Body", s3d.rect(BODY_LENGTH, BODY_WIDTH, r=CORNER_RADIUS), BODY_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X, 0))
lettering = s3d.at(s3d.extrude("Raised HI", s3d.text("HI", 10.0), EMBOSS_DEPTH), z=BODY_DEPTH)
s3d.join(body, lettering)