import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_HEIGHT = 30
CORNER_RADIUS = 5
TOP_CHAMFER = 2

body = s3d.extrude("RoundedChamferedBox", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=CORNER_RADIUS), BASE_HEIGHT)
s3d.chamfer(body, TOP_CHAMFER, edges="top")