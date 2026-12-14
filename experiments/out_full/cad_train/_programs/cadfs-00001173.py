import sand3d as s3d

LENGTH = 1076
WIDTH = 495
THICKNESS = 21
CHAMFER_WIDTH = 2
BEVEL_SEGMENTS = 1

plate = s3d.extrude("ChamferedPlate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.chamfer(plate, CHAMFER_WIDTH, edges="all")