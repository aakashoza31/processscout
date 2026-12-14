import sand3d as s3d

PLATE_SIZE = 100
RIB_OFFSET = 5
RIB_HEIGHT = 5
PLATE_THICKNESS = 1
RIB_SIZE = PLATE_SIZE - 2 * RIB_OFFSET

plate = s3d.box("Stepped plate", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_SIZE, RIB_SIZE, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)