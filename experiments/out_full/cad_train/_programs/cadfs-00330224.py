import sand3d as s3d

OUTER_WIDTH = 92.0
OUTER_DEPTH = OUTER_WIDTH
OUTER_HEIGHT = OUTER_WIDTH
EDGE_CHAMFER = 6.0

part = s3d.box("ChamferedBlock", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.chamfer(part, EDGE_CHAMFER, edges="all")