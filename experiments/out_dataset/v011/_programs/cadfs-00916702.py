import sand3d as s3d

OUTER_RADIUS = 4.0
INNER_RADIUS = 3.75
PIPE_LENGTH = 40.0
CUT_RADIUS = 3.9
CUT_CENTER_Y = 19.86
CUT_START_Z = 0.0
CUT_END_Z = 30.0
CUT_LENGTH = CUT_END_Z - CUT_START_Z

pipe = s3d.at(s3d.tube("SweptPart", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, PIPE_LENGTH), rx=90, y=PIPE_LENGTH / 2)
cutter = s3d.at(s3d.cylinder("SweepCut", 2 * CUT_RADIUS, CUT_LENGTH), y=CUT_CENTER_Y, z=CUT_START_Z)
s3d.cut(pipe, cutter)