import sand3d as s3d
LENGTH = 2438.4
WIDTH = 1219.2
THICKNESS = 1.27

plate = s3d.extrude("RectangularPlate", s3d.rect(LENGTH, WIDTH), THICKNESS)
