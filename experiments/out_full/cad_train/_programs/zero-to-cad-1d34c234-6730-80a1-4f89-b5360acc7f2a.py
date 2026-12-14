import sand3d as s3d

WIDTH = 60
DEPTH = 60
HEIGHT = 40
RADIUS = 15

loft = s3d.loft("Loft", s3d.rect(WIDTH, DEPTH), s3d.at(s3d.circle(2 * RADIUS), z=HEIGHT))