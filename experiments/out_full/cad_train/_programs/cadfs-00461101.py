import sand3d as s3d

BASE_LENGTH = 132.08
BASE_WIDTH = 50.8
UPPER_LENGTH = 38.1
UPPER_WIDTH = 31.75
BASE_HEIGHT = 25.4
UPPER_HEIGHT = 25.4

base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT), y=-10.928)
upper = s3d.at(s3d.box("upper", UPPER_LENGTH, UPPER_WIDTH, UPPER_HEIGHT), x=-19.0807, y=20.453, z=BASE_HEIGHT)
s3d.join(base, upper)