import sand3d as s3d

WIDTH = 146.05
HEIGHT = 76.2
THICKNESS = 19.05
HOLE_DIAMETER = 25.4
HOLE_X = 43.41

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, 1.56))