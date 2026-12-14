import sand3d as s3d

BOX_LENGTH = 80
BOX_WIDTH = 80
BOX_HEIGHT = 12
CHAMFER_SIZE = 1.0

part = s3d.box("ChamferedBox", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE)