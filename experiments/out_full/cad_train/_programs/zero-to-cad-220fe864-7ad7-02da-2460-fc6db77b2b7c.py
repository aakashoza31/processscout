import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_THICKNESS = 5
RIB_WIDTH = 8
RIB_DEPTH = 3
RIB_HEIGHT = 2

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)