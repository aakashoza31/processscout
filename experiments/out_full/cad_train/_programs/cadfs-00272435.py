import sand3d as s3d

PLATE_WIDTH = 50.8
PLATE_HEIGHT = 50.8
PLATE_DEPTH = 25.4
HOLE_1_RADIUS = 7.82
HOLE_2_RADIUS = 9.7

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_1_RADIUS, on=(-11.52, -11.89))
s3d.hole(plate, 2 * HOLE_2_RADIUS, on=(1.22, 9.67))