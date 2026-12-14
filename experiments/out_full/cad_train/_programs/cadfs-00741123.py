import sand3d as s3d

SIDE_LENGTH = 100.0
THICKNESS = 25.0
HOLE_DIAMETER = 4.2

plate = s3d.box("Plate", SIDE_LENGTH, SIDE_LENGTH, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
