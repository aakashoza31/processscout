import sand3d as s3d

WIDTH = 24
HEIGHT = 27
DEPTH = 2
CHAMFER_WIDTH = 2

plate = s3d.extrude("ChamferedPlate", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_WIDTH), DEPTH)