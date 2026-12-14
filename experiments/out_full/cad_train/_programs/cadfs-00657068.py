import sand3d as s3d

SIDE_LENGTH = 25.54
HOLE_RADIUS = 3.81
THICKNESS = 7.72

plate = s3d.box("Plate", SIDE_LENGTH, SIDE_LENGTH, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2)
