import sand3d as s3d

OUTER_X = 110
HALF_X = OUTER_X / 2
HEX_RADIUS = 95.26
DEPTH = 5

plate = s3d.extrude("HexagonalPrism", s3d.poly([(OUTER_X, 0), (HALF_X, -HEX_RADIUS), (-HALF_X, -HEX_RADIUS), (-OUTER_X, 0), (-HALF_X, HEX_RADIUS), (HALF_X, HEX_RADIUS)]), DEPTH)