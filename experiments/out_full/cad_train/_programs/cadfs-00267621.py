import sand3d as s3d

WIDTH = 91.44
HEIGHT = 64.77
DEPTH = 25.4
CORNER_RADIUS = 5.08

block = s3d.extrude("RoundedBlock", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)