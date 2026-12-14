import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 20
CHAMFER_SIZE = 1

box = s3d.box("ChamferedBox", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(box, CHAMFER_SIZE, edges="side")