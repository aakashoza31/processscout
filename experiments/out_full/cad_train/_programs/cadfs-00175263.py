import sand3d as s3d

LOWER_CENTER_X = -19.37
LOWER_CENTER_Y = 20.41
LOWER_RADIUS = 23.87
UPPER_CENTER_X = -19.2
UPPER_CENTER_Y = 19.92
UPPER_RADIUS = 46.69
LOFT_DEPTH = 508
SEGMENT_COUNT = 128

lower = s3d.at(s3d.circle(2 * LOWER_RADIUS), on=s3d.Frame((LOWER_CENTER_X - UPPER_CENTER_X, LOWER_CENTER_Y - UPPER_CENTER_Y, 0)))
upper = s3d.at(s3d.circle(2 * UPPER_RADIUS), on=s3d.Frame((0, 0, LOFT_DEPTH)))
loft = s3d.loft("Loft", lower, upper)