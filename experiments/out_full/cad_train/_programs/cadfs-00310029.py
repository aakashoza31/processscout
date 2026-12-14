import sand3d as s3d

HALF_WIDTH = 50.16
HALF_HEIGHT = 45.46
DEPTH = 100.0
CHAMFER_WIDTH = 5.08

block = s3d.extrude("ChamferedBlock", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), DEPTH, taper=0)
s3d.chamfer(block, CHAMFER_WIDTH, edges="top")