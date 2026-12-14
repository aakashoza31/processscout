import sand3d as s3d

HALF_WIDTH = 75.0
HALF_DEPTH = 75.0
THICKNESS = 12.7
CHAMFER_WIDTH = 12.7

plate = s3d.extrude("ChamferedPlate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_DEPTH), THICKNESS)
s3d.chamfer(plate, CHAMFER_WIDTH, edges="top")