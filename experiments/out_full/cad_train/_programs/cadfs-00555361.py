import sand3d as s3d
OUTER_RADIUS = 2.0
INNER_RADIUS = 1.0
BODY_DEPTH = 2.0
HOLE_DIAMETER = 1.75
HOLE_LENGTH = OUTER_RADIUS * 4.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, INNER_RADIUS * 2)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, 0, BODY_DEPTH / 2), (0, 1, 0)))