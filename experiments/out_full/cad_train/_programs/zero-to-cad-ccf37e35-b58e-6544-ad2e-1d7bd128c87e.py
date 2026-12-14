import sand3d as s3d

WIDTH = 20
DEPTH = 10
HEIGHT = 80
CHAMFER = 0.5

block = s3d.extrude("ChamferedBlock", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)