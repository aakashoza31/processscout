import sand3d as s3d

LENGTH = 100.0
WIDTH = 20.0
CORNER_RADIUS = 3.0
DEPTH = 4.0

plate = s3d.extrude("RoundedPlate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), DEPTH)
