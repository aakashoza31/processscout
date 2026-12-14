import sand3d as s3d

TOTAL_LENGTH = 90.0
BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
TOP_DIAMETER = 60.0
STEP_HEIGHT = 10.0
SCALE_FACTOR = 0.85
GROOVE_WIDTH = 15.0
GROOVE_HEIGHT = 5.0
GROOVE_LENGTH = TOTAL_LENGTH * 0.8
CHAMFER_DEPTH = 2.0

body = s3d.loft("BrakePistonGuide",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR, BASE_HEIGHT * SCALE_FACTOR), z=10),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 2, BASE_HEIGHT * SCALE_FACTOR ** 2), z=20),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 3, BASE_HEIGHT * SCALE_FACTOR ** 3), z=30),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 4, BASE_HEIGHT * SCALE_FACTOR ** 4), z=40),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 5, BASE_HEIGHT * SCALE_FACTOR ** 5), z=50),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 6, BASE_HEIGHT * SCALE_FACTOR ** 6), z=60),
    s3d.at(s3d.rect(BASE_WIDTH * SCALE_FACTOR ** 7, BASE_HEIGHT * SCALE_FACTOR ** 7), z=70),
    s3d.at(s3d.circle(TOP_DIAMETER), z=TOTAL_LENGTH))
groove = s3d.at(s3d.box("GrooveCutter", GROOVE_LENGTH, GROOVE_WIDTH, GROOVE_HEIGHT), x=BASE_WIDTH / 2 - GROOVE_LENGTH / 2, z=TOTAL_LENGTH / 2)
s3d.cut(body, groove)
top_cutter = s3d.at(s3d.box("TopOpeningCutter", TOP_DIAMETER * 1.1, CHAMFER_DEPTH * 2, CHAMFER_DEPTH), z=TOTAL_LENGTH - CHAMFER_DEPTH / 2, rx=45)
s3d.cut(body, top_cutter)