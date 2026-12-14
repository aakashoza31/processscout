import sand3d as s3d

BASE_WIDTH = 40
BASE_DEPTH = 30
BASE_HEIGHT = 6
UPPER_WIDTH = 20
UPPER_DEPTH = 15
UPPER_HEIGHT = 4

base = s3d.box("SteppedBlock_Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("SteppedBlock_Upper", UPPER_WIDTH, UPPER_DEPTH, UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, upper)