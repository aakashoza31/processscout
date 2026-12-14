import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 20
CHAMFER_SIZE = 2

cube = s3d.box("cube", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(cube, CHAMFER_SIZE)