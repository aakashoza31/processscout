import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
CHAMFER_SIZE = 1

box = s3d.box("box", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(box, CHAMFER_SIZE, edges="side")