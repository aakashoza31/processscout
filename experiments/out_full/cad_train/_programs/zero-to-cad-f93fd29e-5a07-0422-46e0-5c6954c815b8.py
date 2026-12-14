import sand3d as s3d

BASE_WIDTH = 40
BASE_DEPTH = 30
BASE_HEIGHT = 10
RIB_WIDTH = 5
RIB_LENGTH = 30
RIB_HEIGHT = 3
RIB_X = -20
RIB_Y = 0

base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT), x=RIB_WIDTH / 4, z=0)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=RIB_X + RIB_WIDTH / 4, z=BASE_HEIGHT / 2)
s3d.join(base, rib)
