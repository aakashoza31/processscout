import sand3d as s3d

OUTER_DIAMETER = 60.0
CAP_THICKNESS = 15.0
BORE_BASE_DIAMETER = 20.0
BORE_TOP_DIAMETER = 12.0
BORE_LENGTH = 12.0
THREAD_LENGTH = 8.0
THREAD_MINOR_RADIUS = BORE_TOP_DIAMETER / 2.0 - 0.5
CHAMFER_DISTANCE = 0.8

body = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
cone_cutter = s3d.at(s3d.cone("bore taper", BORE_LENGTH * 2, BORE_BASE_DIAMETER, BORE_TOP_DIAMETER / 2), z=CAP_THICKNESS - BORE_LENGTH / 2)
thread_cutter = s3d.at(s3d.cylinder("thread relief", THREAD_MINOR_RADIUS * 2, THREAD_LENGTH), z=CAP_THICKNESS - BORE_LENGTH - THREAD_LENGTH / 2)
s3d.cut(body, cone_cutter, thread_cutter)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")