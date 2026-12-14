import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 0.8

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")