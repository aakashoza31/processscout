import sand3d as s3d
BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
CHAMFER = 0.5

shape = s3d.extrude("ChamferedBox", s3d.rect(BOX_WIDTH, BOX_DEPTH, chamfer=CHAMFER), BOX_HEIGHT)
