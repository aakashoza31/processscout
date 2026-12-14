import sand3d as s3d

OUTER_RADIUS = 12.7
CENTRAL_RADIUS = 4.0005
HOLE_RADIUS = 1.68
BODY_HEIGHT = 25.4
CENTRAL_FILL_DEPTH = 7.62

body = s3d.cylinder("ParametricPart", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.hole(body, CENTRAL_RADIUS * 2, depth=BODY_HEIGHT - CENTRAL_FILL_DEPTH, on=s3d.Frame((0, 0, BODY_HEIGHT)))
# Fixed asymmetric flange-hole centres, relative to the centred body and rounded to 0.01 mm.
HOLE_CENTERS = [
    (-6.42, 7.34),
    (7.24, 7.34),
    (-6.42, -7.06),
    (6.20, -7.06),
]
s3d.hole(body, HOLE_RADIUS * 2, on=HOLE_CENTERS)