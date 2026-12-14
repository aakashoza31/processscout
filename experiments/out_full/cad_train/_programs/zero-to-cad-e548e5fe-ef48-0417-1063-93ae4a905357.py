import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
PLATE_CORNER_RADIUS = 4.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, 2.0, edges="all")