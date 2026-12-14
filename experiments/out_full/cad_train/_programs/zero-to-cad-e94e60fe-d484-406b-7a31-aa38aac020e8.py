import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
CHAMFER_SIZE = 0.5

part = s3d.box("Part", BOX_WIDTH / 2, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE)