import sand3d as s3d

BASE_WIDTH = 100.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 10.0
UPPER_WIDTH = 90.0
UPPER_DEPTH = 40.0
UPPER_HEIGHT = 5.0

base = s3d.box("SteppedSolid", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("Upper", UPPER_WIDTH, UPPER_DEPTH, UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, upper)