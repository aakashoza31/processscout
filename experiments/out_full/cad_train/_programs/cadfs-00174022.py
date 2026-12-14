import sand3d as s3d

LENGTH = 150
WIDTH = 51.5
THICKNESS = 25
HOLE_X = 61.06
HOLE_Y = 21.645
HOLE_DIAMETER = 2.89

plate = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))