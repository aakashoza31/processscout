import sand3d as s3d

WIDTH = 101.6
DEPTH = 50
HEIGHT = 25
CHAMFER_WIDTH = 5

block = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(block, CHAMFER_WIDTH, edges="side")