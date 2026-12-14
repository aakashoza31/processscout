import sand3d as s3d

LENGTH = 114.5
WIDTH = 20
HOLE_RADIUS = 7.5
THICKNESS = 5

plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, 0))