import sand3d as s3d

PLATE_WIDTH = 38.0
PLATE_DEPTH = PLATE_WIDTH
PLATE_THICKNESS = 3.0
HOLE_DIAMETER = 4.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-14.0, 4.0), (-14.0, 14.0), (0.0, 4.0), (0.0, 14.0), (4.0, -4.0)])