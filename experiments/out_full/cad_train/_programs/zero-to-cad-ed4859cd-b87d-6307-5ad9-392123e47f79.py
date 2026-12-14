import sand3d as s3d
RECT_WIDTH = 60
RECT_DEPTH = 30
EXTRUDE_HEIGHT = 10
CHAMFER_SIZE = 1

base = s3d.extrude("ChamferedBase", s3d.rect(RECT_WIDTH, RECT_DEPTH, chamfer=CHAMFER_SIZE), EXTRUDE_HEIGHT)