import sand3d as s3d

PLATE_RADIUS = 30
PLATE_THICKNESS = 5
RIB_CENTER_X = 0
RIB_CENTER_Y = 20
RIB_WIDTH = 5
RIB_LENGTH = 5
RIB_EXTRUSION = 2

plate = s3d.cylinder("plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), 2 * RIB_EXTRUSION, both=True), x=RIB_CENTER_X, y=RIB_CENTER_Y, z=PLATE_THICKNESS)
s3d.join(plate, rib)