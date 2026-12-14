import sand3d as s3d

OUTER_D = 60
INNER_D = 50
LENGTH = 40

body = s3d.extrude("tube", s3d.circle(OUTER_D), LENGTH)
s3d.hole(body, INNER_D)
s3d.transform(body, rx=90, z=-LENGTH / 2)