import sand3d as s3d

STEM_BODY_LENGTH = 45.0
STEM_BODY_DIA = 30.0
SHOULDER_LENGTH = 15.0
SHOULDER_DIA = 50.0
THREAD_LENGTH = 20.0
THREAD_DIA = 20.0
OR_GROOVE_DEPTH = 2.0
SPLIT_GROOVE_WIDTH = 5.0
SPLIT_GROOVE_DEPTH = 3.0
CHAMFER_DIST = 0.5

body = s3d.cylinder("ValveStem", STEM_BODY_DIA, STEM_BODY_LENGTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_DIA, SHOULDER_LENGTH), z=STEM_BODY_LENGTH)
thread_tip = s3d.at(s3d.cylinder("ThreadTip", THREAD_DIA, THREAD_LENGTH), z=STEM_BODY_LENGTH + SHOULDER_LENGTH)
s3d.join(body, shoulder, thread_tip)
groove = s3d.at(s3d.box("SplitGrooveCutter", SPLIT_GROOVE_WIDTH, SPLIT_GROOVE_DEPTH, STEM_BODY_LENGTH), x=STEM_BODY_DIA / 2 - SPLIT_GROOVE_DEPTH / 2, y=-SPLIT_GROOVE_DEPTH / 2)
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_DIST, angle=30)
