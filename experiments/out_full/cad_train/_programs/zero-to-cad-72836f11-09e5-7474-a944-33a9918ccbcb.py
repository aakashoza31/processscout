import sand3d as s3d

OUTER_RADIUS = 40.0
TOP_RADIUS = 15.0
CAP_HEIGHT = 30.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 4.0
THREAD_DIAMETER = 10.0
CHAMFER_SIZE = 1.0

body = s3d.cone("Cap", OUTER_RADIUS * 2, CAP_HEIGHT, d2=TOP_RADIUS * 2)
cutter = s3d.at(s3d.box("side groove", GROOVE_WIDTH, GROOVE_DEPTH, CAP_HEIGHT), x=OUTER_RADIUS - GROOVE_DEPTH / 2, y=-GROOVE_DEPTH / 2, z=-CAP_HEIGHT / 2)
s3d.cut(body, cutter)
s3d.hole(body, THREAD_DIAMETER)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")