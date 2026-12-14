import sand3d as s3d

HALF_WIDTH = 1231
HALF_HEIGHT = 2000
THICKNESS = 6

plate = s3d.extrude("RectangularPlate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), THICKNESS)