import sand3d as s3d

OVERALL_LENGTH = 80.0
RADIUS_BODY = 20.0
RADIUS_THREAD = 15.0
THREAD_LENGTH = 20.0
CHAMFER_DISTANCE = 0.5

shoulder_z = OVERALL_LENGTH - THREAD_LENGTH - 5
thread_start_z = OVERALL_LENGTH - THREAD_LENGTH
chamfer_start_z = OVERALL_LENGTH - CHAMFER_DISTANCE
chamfer_top_radius = RADIUS_THREAD - CHAMFER_DISTANCE

body = s3d.revolve("Body", [(0, 0), (RADIUS_BODY, 0), (RADIUS_BODY, shoulder_z), (RADIUS_THREAD, thread_start_z), (RADIUS_THREAD, chamfer_start_z), (chamfer_top_radius, OVERALL_LENGTH), (0, OVERALL_LENGTH)])