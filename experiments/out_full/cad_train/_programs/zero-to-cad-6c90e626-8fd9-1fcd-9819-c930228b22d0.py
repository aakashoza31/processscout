import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_HEIGHT = 5
RIB_WIDTH = 6
RIB_DEPTH = 2
RIB_HEIGHT = 3

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=PLATE_HEIGHT)
s3d.join(plate, rib)