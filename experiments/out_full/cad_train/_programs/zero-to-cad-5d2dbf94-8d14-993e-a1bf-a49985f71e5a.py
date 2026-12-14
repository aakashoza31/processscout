import sand3d as s3d

BOX_WIDTH = 30
BOX_DEPTH = 20
BOX_HEIGHT = 5
CHAMFER_DISTANCE = 1.0

part = s3d.box("part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")