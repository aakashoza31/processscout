import sand3d as s3d

OUTER_RADIUS = 6.35
HOLE_DIAMETER = 10.0838
DEPTH = 5.0

ring = s3d.tube("AnnularExtrusion", OUTER_RADIUS * 2, HOLE_DIAMETER, DEPTH)