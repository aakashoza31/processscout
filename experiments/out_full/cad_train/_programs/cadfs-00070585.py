import sand3d as s3d

BASE_WIDTH = 75
BASE_HEIGHT = 19
BASE_LENGTH = 2208
RIB_WIDTH = 19
RIB_LENGTH = 2094
RIB_DEPTH = 50

base = s3d.at(s3d.box("Main extrusion", BASE_WIDTH, BASE_HEIGHT, BASE_LENGTH), x=0, y=BASE_DEPTH if False else 25, z=BASE_LENGTH / 2)
rib = s3d.at(s3d.box("Side extrusion", RIB_WIDTH, RIB_DEPTH, RIB_LENGTH), x=-10, y=-9.5, z=BASE_LENGTH / 2)
s3d.join(base, rib)