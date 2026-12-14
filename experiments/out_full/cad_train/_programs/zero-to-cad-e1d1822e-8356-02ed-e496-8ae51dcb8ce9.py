import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 45.0
PLATE_THICKNESS = 6.0
FILLET_RADIUS = 2.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")