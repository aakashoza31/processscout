import sand3d as s3d

OUTER_DIAMETER = 63.5
INNER_DIAMETER = 4.699
THICKNESS = 1.5875

washer = s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(washer, INNER_DIAMETER)
