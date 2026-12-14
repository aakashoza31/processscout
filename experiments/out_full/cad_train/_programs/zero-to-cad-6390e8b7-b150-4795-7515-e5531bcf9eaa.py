import sand3d as s3d

BASE_WIDTH = 40.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 6.0
CHAMFER = 0.5
FILLET_RADIUS = 0.8

body = s3d.extrude("ZSpacer", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER), BASE_THICKNESS)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")