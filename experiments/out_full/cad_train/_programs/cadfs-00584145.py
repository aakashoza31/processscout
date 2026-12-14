import sand3d as s3d

WIDTH = 87.21
HEIGHT = 7.390
PLATE_THICKNESS = 7.88
CORNER_RADIUS = 3.695
HOLE_DIAMETER = 4.8
HOLE_PITCH = 8.0
HOLE_COUNT = 11

plate = s3d.extrude("Perforated bar", s3d.rect(WIDTH, HEIGHT), PLATE_THICKNESS)
s3d.soften(plate, CORNER_RADIUS, angle=30)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_PITCH))