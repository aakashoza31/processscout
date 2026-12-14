import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_HEIGHT = 10
RIB_WIDTH = 2
RIB_DEPTH = 2
RIB_HEIGHT = 2
RIB_Z = 5

part = s3d.box("part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=BASE_HEIGHT / 2 + RIB_Z - RIB_HEIGHT / 2)
s3d.join(part, rib)