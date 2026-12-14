import sand3d as s3d

OUTER_WIDTH = 25.4
INSET = 1.651
BODY_WIDTH = OUTER_WIDTH - 2.0 * INSET
BODY_HEIGHT = 10.0
EXTRUSION_OFFSET = 25.0
CHAMFER_WIDTH = 2.0

block = s3d.extrude("ChamferedBlock", s3d.rect(BODY_WIDTH, BODY_WIDTH), BODY_HEIGHT)
s3d.chamfer(block, CHAMFER_WIDTH, edges="top")