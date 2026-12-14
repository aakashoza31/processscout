import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CUTOUT_LENGTH = 30.0
CUTOUT_WIDTH = 20.0
CHAMFER_DISTANCE = 3.0

plate = s3d.extrude("Chamfered plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
