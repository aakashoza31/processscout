import sand3d as s3d

SQUARE_SIDE = 400
EXTRUDE_DEPTH = 30
CHAMFER_WIDTH = 15

part = s3d.box("ChamferedSquare", SQUARE_SIDE, SQUARE_SIDE, EXTRUDE_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="top", angle=45)
