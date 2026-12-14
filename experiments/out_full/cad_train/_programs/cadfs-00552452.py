import sand3d as s3d

PLATE_WIDTH = 84.0
PLATE_HEIGHT = 58.5
PLATE_THICKNESS = 1.0
HOLE_DIAMETER = 2.6

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-32.5, 26.0), (32.5, 26.0), (-24.0, -26.0), (24.0, -26.0)])