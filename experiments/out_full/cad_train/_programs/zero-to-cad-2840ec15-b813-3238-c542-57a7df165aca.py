import sand3d as s3d
BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 5
CHAMFER_SIZE = 0.5
body = s3d.box("ChamferedBox", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")