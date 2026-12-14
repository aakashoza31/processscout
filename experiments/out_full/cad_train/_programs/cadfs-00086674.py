import sand3d as s3d

WIDTH = 52.832
HEIGHT = 21.59
DEPTH = 4.7752
CORNER_RADIUS = 1.27

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)