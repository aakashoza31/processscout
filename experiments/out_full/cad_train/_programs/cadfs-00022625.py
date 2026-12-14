import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 100.0
PLATE_DEPTH = 4.0
HOLE_DIAMETER = 3.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=[(-29.77, 0.0), (-13.77, 0.0), (16.23, 0.0)])