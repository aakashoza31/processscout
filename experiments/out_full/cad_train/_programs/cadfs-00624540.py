import sand3d as s3d
LENGTH = 215.0
WIDTH = 80.0
THICKNESS = 4.0
CORNER_RADIUS = 4.0
OFFSET = 25.0
plate = s3d.extrude("RoundedPlate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
