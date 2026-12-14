import sand3d as s3d

SIDE_LENGTH = 50.0
THICKNESS = 9.0
CHAMFER_WIDTH = 6.0

plate = s3d.extrude("Plate", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), THICKNESS)
s3d.chamfer(plate, CHAMFER_WIDTH, edges="top")