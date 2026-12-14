import sand3d as s3d

OUTER_D = 60
INNER_D = 40
THICKNESS = 10

part = s3d.extrude("ring", s3d.circle(OUTER_D), THICKNESS)
s3d.hole(part, INNER_D)
