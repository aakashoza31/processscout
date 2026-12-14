import sand3d as s3d

BASE_LENGTH = 482.6
BASE_WIDTH = 19.05
BASE_HEIGHT = 25.4
GROOVE_LENGTH = 457.2
GROOVE_WIDTH = 6.35
GROOVE_DEPTH = 19.05

groove = s3d.box("groove cutter", GROOVE_LENGTH, GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.at(groove, x=0, y=0, z=BASE_HEIGHT - GROOVE_DEPTH)
body = s3d.box("GroovedSolid", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
body = s3d.cut(body, groove)
