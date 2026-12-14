import sand3d as s3d

DEPTH = 200

# The six rounded XY vertices of the source sketch outline.
PROFILE = [(-36.43, 40.95), (17.25, 52.03), (53.68, 11.08), (36.43, -40.95), (-17.25, -52.03), (-53.68, -11.08)]

prism = s3d.extrude("HexagonalPrism", s3d.poly(PROFILE), DEPTH)