import sand3d as s3d

PRISM_DEPTH = 200
PROFILE_RADIUS = 7.239

# Six measured vertices of the regular hexagonal sketch, rounded to 0.01 mm.
HEXAGON_PROFILE_POINTS = [(4.71, 5.50), (7.12, -1.33), (2.40, -6.83), (-4.71, -5.50), (-7.12, 1.33), (-2.40, 6.83)]
prism = s3d.extrude("HexagonalPrism", s3d.poly(HEXAGON_PROFILE_POINTS), PRISM_DEPTH)