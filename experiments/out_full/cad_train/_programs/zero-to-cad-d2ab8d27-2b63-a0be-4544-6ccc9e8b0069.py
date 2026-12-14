import sand3d as s3d
OUTER_RADIUS = 30.0
TOTAL_LENGTH = 80.0
SMALL_RADIUS = 10.0
LARGE_RADIUS = 28.0
TRANSITION_START = 20.0
CHAMFER_DIST = 1.0
THREAD_PITCH = 3.0
THREAD_LENGTH = 20.0
THREAD_DIAMETER = 24.0
base = s3d.cylinder("Base", OUTER_RADIUS * 2, TOTAL_LENGTH)
cavity = s3d.extrude("Cavity", s3d.poly([(SMALL_RADIUS, 0), (SMALL_RADIUS, TRANSITION_START), (LARGE_RADIUS, TOTAL_LENGTH), (0, TOTAL_LENGTH)]), TOTAL_LENGTH + 2.0, on=s3d.Frame((0, 0, -1)))
s3d.cut(base, cavity)
thread = s3d.at(s3d.cylinder("ThreadCylinder", THREAD_DIAMETER, THREAD_LENGTH), z=TOTAL_LENGTH - THREAD_LENGTH)
s3d.join(base, thread)
s3d.chamfer(base, CHAMFER_DIST, edges="top")