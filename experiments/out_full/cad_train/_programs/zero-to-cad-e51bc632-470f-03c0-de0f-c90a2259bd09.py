import sand3d as s3d

SHOULDER_DIA = 40
SHAFT_DIA = 30
SHOULDER_LEN = 15
SHAFT_LEN = 35
BORE_DIA = 16
KEYWAY_WIDTH = 8
KEYWAY_DEPTH = 6
CHAMFER_SIZE = 0.8

body = s3d.cylinder("body", SHAFT_DIA, SHAFT_LEN)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIA, SHOULDER_LEN), z=SHAFT_LEN)
s3d.join(body, shoulder)
s3d.hole(body, BORE_DIA)
keyway = s3d.at(s3d.box("keyway", KEYWAY_DEPTH * 1.5, KEYWAY_DEPTH, KEYWAY_WIDTH), x=SHAFT_DIA / 2 - KEYWAY_DEPTH / 2, z=SHAFT_LEN / 2 - KEYWAY_WIDTH / 2)
s3d.cut(body, keyway)
s3d.chamfer(body, CHAMFER_SIZE / 2, angle=20)