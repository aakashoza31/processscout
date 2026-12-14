import sand3d as s3d

WIDTH = 10
DEPTH = 10
HEIGHT = 2
CHAMFER = 1

part = s3d.extrude("ChamferedBox", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)