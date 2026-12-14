import sand3d as s3d

WIDTH = 80
DEPTH = 60
HEIGHT = 6
CHAMFER_SIZE = 3

plate = s3d.extrude("ChamferedPlate", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER_SIZE), HEIGHT)
