import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
BEVEL_DISTANCE = 1.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS, taper=0)
s3d.chamfer(plate, BEVEL_DISTANCE, edges="top")