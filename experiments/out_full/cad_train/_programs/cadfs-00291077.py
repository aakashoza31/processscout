import sand3d as s3d

LENGTH = 495.3
HEIGHT = 88.9
THICKNESS = 38.1
HOLE_DIAMETER = 3.175
EDGE_INSET = 19.05

plate = s3d.box("Part", LENGTH, THICKNESS, HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, LENGTH - 2 * EDGE_INSET, HEIGHT - 2 * EDGE_INSET).turn(rx=90))