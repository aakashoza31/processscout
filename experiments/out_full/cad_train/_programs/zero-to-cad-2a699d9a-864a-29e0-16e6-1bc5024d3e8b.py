import sand3d as s3d

LENGTH = 80
WIDTH = 60
HEIGHT = 5
CHAMFER_SIZE = 1

plate = s3d.extrude("ChamferedPlate", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_SIZE), HEIGHT, both=True)
s3d.at(plate, z=HEIGHT / 2)