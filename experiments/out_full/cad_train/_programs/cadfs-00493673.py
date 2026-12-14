import sand3d as s3d

RADIUS = 44.32
UPPER_X = 42.15
UPPER_Y = 13.7
LOWER_X = 26.05
LOWER_Y = -35.86
EXTRUSION_DEPTH = 150

profile = [(0, RADIUS), (UPPER_X, UPPER_Y), (LOWER_X, LOWER_Y), (-LOWER_X, LOWER_Y), (-UPPER_X, UPPER_Y)]
solid = s3d.extrude("PentagonalExtrusion", s3d.poly(profile), EXTRUSION_DEPTH)