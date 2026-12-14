import sand3d as s3d

LENGTH = 100
WIDTH = 80
THICKNESS = 5
HOLE_DIAMETER = 5

plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)