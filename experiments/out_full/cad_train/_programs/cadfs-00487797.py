import sand3d as s3d

BASE_RADIUS = 6.35
BASE_LENGTH = 76.2
UPRIGHT_RADIUS = 5.08
UPRIGHT_HEIGHT = 50.8

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_LENGTH)
base = s3d.at(base, ry=90, x=-BASE_LENGTH / 2, z=BASE_RADIUS)
upright = s3d.cylinder("Upright", UPRIGHT_RADIUS * 2, UPRIGHT_HEIGHT)
upright = s3d.at(upright, z=BASE_RADIUS)
s3d.join(base, upright)