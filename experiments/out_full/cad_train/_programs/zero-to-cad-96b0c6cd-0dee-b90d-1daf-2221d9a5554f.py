import sand3d as s3d

LENGTH = 10
WIDTH = 10
THICKNESS = 1
HOLE_DIAMETER = 2

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)