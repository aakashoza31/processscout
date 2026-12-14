import sand3d as s3d

WIDTH = 67.5
DEPTH = 15.5
HEIGHT = 79
CHAMFER = 2.75

s3d.extrude("ChamferedSweep", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
