import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
OUTER_FILLET = 4.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")