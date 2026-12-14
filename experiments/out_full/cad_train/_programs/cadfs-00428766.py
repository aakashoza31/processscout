import sand3d as s3d
SMALL_RADIUS = 5
LARGE_RADIUS = 7.5
SMALL_DEPTH = 184
LARGE_DEPTH = 132
LOWER_LENGTH = (SMALL_DEPTH - LARGE_DEPTH) / 2
SHAFT = s3d.extrude("lower_shaft", s3d.circle(2 * SMALL_RADIUS), LOWER_LENGTH)
MID = s3d.at(s3d.extrude("wide_shaft", s3d.circle(2 * LARGE_RADIUS), LARGE_DEPTH), z=LOWER_LENGTH)
TOP = s3d.at(s3d.extrude("upper_shaft", s3d.circle(2 * SMALL_RADIUS), LOWER_LENGTH), z=LOWER_LENGTH + LARGE_DEPTH)
s3d.join(SHAFT, MID, TOP)