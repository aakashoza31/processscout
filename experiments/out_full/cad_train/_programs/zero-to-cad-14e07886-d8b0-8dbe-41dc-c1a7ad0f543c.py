import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 5
CHAMFER_SIZE = 1

part = s3d.box("ChamferedBox", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE)
