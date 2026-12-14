import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
RIB_WIDTH = 4
RIB_DEPTH = 4
RIB_HEIGHT = 2

solid = s3d.at(s3d.box("solid", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT), z=RIB_HEIGHT)
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
s3d.join(solid, rib)