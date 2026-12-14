import sand3d as s3d

OUTER_RADIUS = 34.37
HOLE_DIAMETER = 6.35
DEPTH = 101.6

body = s3d.tube("Cylinder", OUTER_RADIUS * 2, HOLE_DIAMETER, DEPTH)