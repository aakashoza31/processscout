import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 20.0
SHOULDER_WIDTH = 50.0
SHOULDER_DEPTH = 40.0
SHOULDER_HEIGHT = 30.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
EDGE_CHAMFER = 1.5
EDGE_MARGIN = 5.0
MOUNT_HOLE_DIAMETER = 4.0

base = s3d.box("ZSpacerBlock", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
shoulder = s3d.at(s3d.extrude("shoulder", s3d.rect(SHOULDER_WIDTH, SHOULDER_DEPTH), SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.chamfer(shoulder, EDGE_CHAMFER, edges="top")
s3d.join(base, shoulder)
cavity = s3d.at(s3d.box("cavity_tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_DEPTH), z=BASE_HEIGHT + SHOULDER_HEIGHT / 2 - POCKET_DEPTH / 2)
s3d.cut(base, cavity)
s3d.hole(base, MOUNT_HOLE_DIAMETER)