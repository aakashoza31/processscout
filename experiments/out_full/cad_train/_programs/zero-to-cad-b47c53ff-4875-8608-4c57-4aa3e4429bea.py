import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 10
CHAMFER = 3.0

solid = s3d.box("solid", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(solid, CHAMFER)