import sand3d as s3d

WIDTH = 50.0
HEIGHT = 50.0
THICKNESS = 19.0
EXTRUDE_OFFSET = 25.0
HOLE_RADIUS = 10.76
HOLE_X = -12.21
HOLE_Y = 8.91

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))
s3d.transform(plate, z=EXTRUDE_OFFSET)