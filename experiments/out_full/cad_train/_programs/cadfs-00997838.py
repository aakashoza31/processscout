import sand3d as s3d

WIDTH = 86.18
DEPTH = 84.61
HEIGHT = 25.0
OFFSET = 25.0
CHAMFER = 5.0

block = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(block, CHAMFER, edges="top")