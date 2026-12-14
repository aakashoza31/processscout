import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_HEIGHT = 10
RIB_WIDTH = 8
RIB_LENGTH = 80 - 12
RIB_HEIGHT = 5

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, rib)