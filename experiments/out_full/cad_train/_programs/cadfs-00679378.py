import sand3d as s3d

LOWER_SIDE = 30.0
UPPER_SIDE = 24.0
LOWER_HEIGHT = 35.1
UPPER_HEIGHT = 10.0

lower = s3d.extrude("lower", s3d.rect(LOWER_SIDE, LOWER_SIDE), LOWER_HEIGHT)
upper = s3d.at(s3d.extrude("upper", s3d.rect(UPPER_SIDE, UPPER_SIDE), UPPER_HEIGHT), z=LOWER_HEIGHT)
s3d.join(lower, upper)