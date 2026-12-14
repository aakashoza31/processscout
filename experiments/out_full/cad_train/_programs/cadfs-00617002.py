import sand3d as s3d

PLATE_WIDTH = 508
PLATE_LENGTH = 762
THICKNESS = 19.05
EXTRUSION_OFFSET = 25.4
FILLET_RADIUS = 3.175

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")