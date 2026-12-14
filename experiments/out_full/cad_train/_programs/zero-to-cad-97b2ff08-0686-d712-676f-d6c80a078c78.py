import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 8.0
HUB_RADIUS = 20.0
HUB_EXTRA_THICKNESS = 2.0
OVERLAP = 0.5
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0

plate = s3d.extrude("result", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, PLATE_THICKNESS + HUB_EXTRA_THICKNESS), z=0)
rib_depth = RIB_THICKNESS + OVERLAP
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_depth, rib_depth), z=OVERLAP - rib_depth)
s3d.join(plate, hub, rib)