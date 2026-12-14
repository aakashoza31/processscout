import sand3d as s3d

HALF_WIDTH = 127
HALF_LENGTH = 127
THICKNESS = 103.632
CORNER_RADIUS = 25.4
HOLE_DIAMETER = 50.8

plate = s3d.extrude("RoundedPlate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.transform(plate, z=THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)