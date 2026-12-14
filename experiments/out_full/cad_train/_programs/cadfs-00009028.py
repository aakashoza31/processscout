import sand3d as s3d
BASE_WIDTH = 1000
BASE_DEPTH = 1000
BASE_HEIGHT = 2300
RIB_WIDTH = 1
RIB_HEIGHT = 1
base = s3d.box("ExtrudedBase", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rib = s3d.at(s3d.box("TopAdditiveExtrusion", RIB_WIDTH, BASE_DEPTH, RIB_HEIGHT), x=0, z=BASE_HEIGHT)
s3d.join(base, rib)