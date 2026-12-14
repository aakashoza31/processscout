import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 20
BASE_HEIGHT = 10
RIB_WIDTH = 4
RIB_DEPTH = 5
RIB_HEIGHT = 5

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=[s3d.Frame((10, 0, BASE_HEIGHT)), s3d.Frame((20, 0, BASE_HEIGHT))])
s3d.join(base, ribs)