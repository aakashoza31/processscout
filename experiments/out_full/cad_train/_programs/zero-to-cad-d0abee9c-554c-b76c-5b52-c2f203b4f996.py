import sand3d as s3d

WIDTH = 30
DEPTH = 20
HEIGHT = 10
CHAMFER_SIZE = 1

block = s3d.box("ChamferedBlock", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(block, CHAMFER_SIZE)