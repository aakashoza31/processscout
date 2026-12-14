import sand3d as s3d

BASE_WIDTH = 30
BASE_DEPTH = 10
BASE_HEIGHT = 10
CHAMFER = 2.0

part = s3d.extrude("ChamferedPart", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.chamfer(part, CHAMFER)