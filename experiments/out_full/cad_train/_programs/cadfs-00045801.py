import sand3d as s3d

BASE_WIDTH = 30.0
BASE_LENGTH = 30.0
BASE_DEPTH = 10.0
UPRIGHT_WIDTH = 7.0
UPRIGHT_HEIGHT = 68.3

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_DEPTH)
upright = s3d.at(s3d.box("Upright", UPRIGHT_WIDTH, BASE_LENGTH, UPRIGHT_HEIGHT), x=11.5, z=BASE_DEPTH)
s3d.join(base, upright)