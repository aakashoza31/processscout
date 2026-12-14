import sand3d as s3d

LENGTH = 45
WIDTH = 10
THICKNESS = 2.5
CORNER_RADIUS = WIDTH / 2
HOLE_OFFSET = 15
HOLE_DIAMETER = 2.5

plate = s3d.extrude("RoundedPlate", s3d.slot(LENGTH, WIDTH), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_OFFSET * 2))