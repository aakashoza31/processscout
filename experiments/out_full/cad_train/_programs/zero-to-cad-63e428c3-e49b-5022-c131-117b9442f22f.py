import sand3d as s3d

RADIUS = 10
WIDTH = 20
HEIGHT = 30
OFFSET = 5

loft = s3d.loft("Loft", s3d.at(s3d.circle(RADIUS * 2), z=0), s3d.at(s3d.rect(WIDTH, HEIGHT), z=OFFSET))