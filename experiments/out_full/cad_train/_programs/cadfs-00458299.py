import sand3d as s3d

BASE_WIDTH = 150.0
BASE_DEPTH = 300.0
BASE_HEIGHT = 50.0
UPPER_WIDTH = 100.0
UPPER_DEPTH = 250.0
UPPER_HEIGHT = 1000.0
UPPER_CENTER_Y = -6.57

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
upper = s3d.at(s3d.extrude("upper", s3d.rect(UPPER_WIDTH, UPPER_DEPTH), UPPER_HEIGHT), y=UPPER_CENTER_Y, z=BASE_HEIGHT)
s3d.join(base, upper)