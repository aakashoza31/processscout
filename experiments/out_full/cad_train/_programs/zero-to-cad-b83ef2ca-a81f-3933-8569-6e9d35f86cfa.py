import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
HEIGHT = 6
CHAMFER_SIZE = 2.0

plate = s3d.extrude("ChamferedPlate", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_SIZE), HEIGHT)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom top")