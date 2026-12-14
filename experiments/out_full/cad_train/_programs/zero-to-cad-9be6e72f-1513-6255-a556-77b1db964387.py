import sand3d as s3d
BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 5
CHAMFER = 0.5

box = s3d.box("ChamferedBox", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.chamfer(box, CHAMFER, edges="side")