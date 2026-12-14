import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 30
BASE_HEIGHT = 6
CHAMFER_DISTANCE = 3

base = s3d.box("chamfered_base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
