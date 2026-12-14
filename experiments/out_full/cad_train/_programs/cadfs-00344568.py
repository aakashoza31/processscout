import sand3d as s3d

WIDTH = 156.95
HEIGHT = 248.07
THICKNESS = 5.842
FILLET_RADIUS = 5.08

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), THICKNESS)