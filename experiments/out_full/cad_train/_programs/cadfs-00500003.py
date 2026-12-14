import sand3d as s3d

CIRCLE_RADIUS = 38.59
TOP_Y = 38.59
UPPER_X = 36.7
UPPER_Y = 11.92
LOWER_X = 22.68
LOWER_Y = 31.22
DEPTH = 100

prism = s3d.extrude("PentagonalPrism", s3d.poly([(-UPPER_X, UPPER_Y), (0, TOP_Y), (UPPER_X, UPPER_Y), (LOWER_X, -LOWER_Y), (-LOWER_X, -LOWER_Y)]), DEPTH)
