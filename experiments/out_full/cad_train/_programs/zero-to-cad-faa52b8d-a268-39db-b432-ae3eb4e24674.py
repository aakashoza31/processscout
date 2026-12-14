import sand3d as s3d

OVERALL_LENGTH = 80.0
MAX_DIAMETER = 30.0
NOTCH_DEPTH = (MAX_DIAMETER / 2.0) * 0.2
FLAT_WIDTH = 5.0
FLAT_CUT_DEPTH = MAX_DIAMETER / 2.0 - 2.0
SHOULDER_DIAMETER = 25.0
SHOULDER_LENGTH = 10.0
CHAMFER_DISTANCE = 1.0

body = s3d.cylinder("Body", MAX_DIAMETER, OVERALL_LENGTH)
recess = s3d.cylinder("Inner recess", MAX_DIAMETER - 2.0 * NOTCH_DEPTH, OVERALL_LENGTH)
s3d.cut(body, recess)
flat = s3d.box("Flat cutter", FLAT_WIDTH, OVERALL_LENGTH, FLAT_CUT_DEPTH)
flat = s3d.at(flat, x=MAX_DIAMETER / 2.0 - FLAT_CUT_DEPTH / 2.0)
s3d.cut(body, flat)
shoulder = s3d.cylinder("Shoulder", SHOULDER_DIAMETER, SHOULDER_LENGTH)
shoulder = s3d.at(shoulder, z=OVERALL_LENGTH - SHOULDER_LENGTH)
s3d.join(body, shoulder)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=30)