import sand3d as s3d

WIDTH = 93.29
HEIGHT = 94.54
HOLE_DIAMETER = 88.35
THICKNESS = 8.128

plate = s3d.box("plate", WIDTH, HEIGHT, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)