import sand3d as s3d

LENGTH = 20
WIDTH = 10
HEIGHT = 10
CHAMFER = 1

part = s3d.extrude("ChamferedBox", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER), HEIGHT)