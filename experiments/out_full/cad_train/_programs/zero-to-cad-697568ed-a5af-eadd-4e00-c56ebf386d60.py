import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
PLATE_CORNER_RADIUS = 5.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_SPACING = 30.0
HUB_RADIUS = 8.0
HUB_THICKNESS = PLATE_THICKNESS
RIB_COUNT = 8
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0
RIB_FILLET = 1.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 2.0
HUB_EDGE_FILLET = 0.8

plate = s3d.extrude("base plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, z=0)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS), z=PLATE_THICKNESS / 2)
hub = s3d.fillet(hub, HUB_EDGE_FILLET, edges="top")
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, r=RIB_FILLET), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, HUB_RADIUS + RIB_LENGTH / 2), z=PLATE_THICKNESS / 2)
plate = s3d.join(plate, hub, ribs)
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("bottom"))