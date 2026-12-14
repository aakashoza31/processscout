import sand3d as s3d
WIDTH = 31.0
HEIGHT = 28.0
THICKNESS = 3.0
CORNER_RADIUS = 2.0
plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
