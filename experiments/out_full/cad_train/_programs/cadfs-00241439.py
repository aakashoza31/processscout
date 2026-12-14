import sand3d as s3d

SQUARE_SIDE = 25.0
EXTRUSION_DEPTH = 10.0
CHAMFER_WIDTH = 2.5

block = s3d.extrude("ChamferedBlock", s3d.rect(SQUARE_SIDE, SQUARE_SIDE, chamfer=CHAMFER_WIDTH), EXTRUSION_DEPTH)