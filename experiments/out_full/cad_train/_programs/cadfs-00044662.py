import sand3d as s3d

OUTER_RADIUS = 36.195
THICKNESS = 8.001
HOLE_DIAMETER = 32.512

washer = s3d.extrude("AnnularSolid", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(washer, HOLE_DIAMETER)
