import sand3d as s3d

BASE_LENGTH = 100
BASE_WIDTH = 60
BASE_HEIGHT = 5
RIB_WIDTH = 8
RIB_HEIGHT = 4
RIB_DEPTH = 3

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), x=BASE_LENGTH / 2 + RIB_DEPTH / 2, z=(BASE_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(base, rib)