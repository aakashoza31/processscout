import sand3d as s3d
OUTER_WIDTH = 80
OUTER_HEIGHT = 80
CORNER_RADIUS = 8
THICKNESS = 5
CHAMFER_DISTANCE = 1
plate = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=45)