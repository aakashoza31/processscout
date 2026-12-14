import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0

plate = s3d.extrude("chamfered_plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")