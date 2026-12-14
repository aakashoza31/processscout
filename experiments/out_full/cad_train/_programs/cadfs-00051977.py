import sand3d as s3d

WIDTH = 18.44
HEIGHT = 23.5
THICKNESS = 3
CORNER_RADIUS = 5
HOLE_DIAMETER = 8
HOLE_X = 0.0223
HOLE_Y = 0.68

plate = s3d.extrude("rounded_plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))