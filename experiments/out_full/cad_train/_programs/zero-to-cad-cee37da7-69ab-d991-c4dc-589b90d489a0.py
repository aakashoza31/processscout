import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
MOUTH_CHAMFER = 1.0

profile = s3d.poly([(0, 0), (BASE_WIDTH / 2 - RIB_WIDTH / 2, 0), (BASE_WIDTH / 2 - RIB_WIDTH / 2, -RIB_HEIGHT), (BASE_WIDTH / 2 + RIB_WIDTH / 2, -RIB_HEIGHT), (BASE_WIDTH / 2 + RIB_WIDTH / 2, 0), (BASE_WIDTH, 0), (BASE_WIDTH, BASE_DEPTH), (0, BASE_DEPTH)])
part = s3d.extrude("parametric_base", profile, BASE_HEIGHT)
part = s3d.at(part, x=-BASE_WIDTH / 2, y=-(BASE_DEPTH - RIB_HEIGHT) / 2)
s3d.chamfer(part, MOUTH_CHAMFER, edges="all", angle=30)