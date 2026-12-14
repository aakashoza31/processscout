import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
COLLAR_WIDTH = 20.0
PIN_RADIUS = 5.0
PIN_LENGTH = COLLAR_WIDTH + 2.0
HUB_LENGTH = 3.0
HUB_RADIUS = INNER_RADIUS + 0.2
RIB_COUNT = 8
SLOT_DEPTH = 4.0
SLOT_WIDTH = 4.0
CHAMFER_DIST = 0.5

collar = s3d.tube("collar", OUTER_RADIUS * 2, INNER_RADIUS * 2, COLLAR_WIDTH)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_LENGTH)
s3d.join(collar, hub)
pin = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_LENGTH), z=HUB_LENGTH)
s3d.join(collar, pin)
slot_radius = OUTER_RADIUS - SLOT_DEPTH / 2
slot = s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, COLLAR_WIDTH + 2.0)
s3d.cut(collar, s3d.at(slot, on=s3d.ring(RIB_COUNT, slot_radius)))
s3d.chamfer(collar, CHAMFER_DIST, edges="top", angle=30)