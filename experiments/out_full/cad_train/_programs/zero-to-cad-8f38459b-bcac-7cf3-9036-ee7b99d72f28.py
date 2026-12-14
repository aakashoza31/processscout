import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 80.0
BASE_THICKNESS = 5.0
RIM_WIDTH = 5.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("result", s3d.rect(BASE_WIDTH, BASE_HEIGHT), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.pocket(base, s3d.rect(BASE_WIDTH - 2 * RIM_WIDTH, BASE_HEIGHT - 2 * RIM_WIDTH, r=FILLET_RADIUS), depth=BASE_THICKNESS)