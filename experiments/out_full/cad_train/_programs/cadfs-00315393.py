import sand3d as s3d

WIDTH = 20.0
HEIGHT = 40.0
THICKNESS = 5.0
CORNER_RADIUS = 5.0
RELIEF_WIDTH = 10.0
RELIEF_DEPTH = 2.0

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.pocket(plate, s3d.rect(RELIEF_WIDTH, HEIGHT + 2.0), depth=RELIEF_DEPTH, on=plate.face("top"))