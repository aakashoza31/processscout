import sand3d as s3d

BOX_LENGTH = 20
BOX_WIDTH = 10
BOX_HEIGHT = 5
CHAMFER = 1

part = s3d.extrude("ChamferedBox", s3d.rect(BOX_LENGTH, BOX_WIDTH, chamfer=CHAMFER), BOX_HEIGHT)