import sand3d as s3d

WIDTH = 25.4
HEIGHT = 40.64
THICKNESS = 1.27
CORNER_RADIUS = 2.54

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
