import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 12.0
CORNER_FILLET = 4.0
CHAMFER_SIZE = 0.6

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, CORNER_FILLET, edges="side")
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")