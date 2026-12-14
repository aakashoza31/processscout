import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 70.0
PLATE_THICKNESS = 8.0
OUTER_CHAMFER = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top")
s3d.at(plate, z=PLATE_THICKNESS / 2)