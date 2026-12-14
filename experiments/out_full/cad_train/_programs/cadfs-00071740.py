import sand3d as s3d

WIDTH = 99.06
LENGTH = 154.94
THICKNESS = 1.27
CORNER_RADIUS = 1.27

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, LENGTH, r=CORNER_RADIUS), THICKNESS)
plate = s3d.transform(plate, z=-THICKNESS)
