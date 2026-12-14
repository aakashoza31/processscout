import sand3d as s3d

WIDTH = 60.0
HEIGHT = 45.0
DEPTH = 20.0
CHAMFER_WIDTH = 1.0

block = s3d.box("ChamferedBlock", WIDTH, HEIGHT, DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH, edges="all")