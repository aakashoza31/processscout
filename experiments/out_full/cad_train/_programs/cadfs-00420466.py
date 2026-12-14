import sand3d as s3d

WIDTH = 4.3
LENGTH = 9.8
HEIGHT = 1.25
CHAMFER_WIDTH = 0.2

block = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, LENGTH), HEIGHT)
s3d.chamfer(block, CHAMFER_WIDTH, edges="top", angle=45)