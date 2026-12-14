import sand3d as s3d

IMPELLER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
HUB_LENGTH = 20.0
SKIRT_HEIGHT = 15.0
RIB_COUNT = 6
RIB_HEIGHT = 8.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 0.8
BEARING_HOLE_DIAMETER = 10.0
MOUNTING_HOLE_DIAMETER = 4.0

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH)
skirt_profile = s3d.poly([(HUB_DIAMETER / 2, 0), (IMPELLER_DIAMETER / 2, 0), (IMPELLER_DIAMETER / 2, SKIRT_HEIGHT - CHAMFER_SIZE), (IMPELLER_DIAMETER / 2 - CHAMFER_SIZE, SKIRT_HEIGHT), (HUB_DIAMETER / 2, SKIRT_HEIGHT)])
skirt = s3d.at(s3d.revolve("skirt", skirt_profile), z=HUB_LENGTH)
s3d.join(hub, skirt)
s3d.hole(hub, BEARING_HOLE_DIAMETER)
s3d.hole(hub, MOUNTING_HOLE_DIAMETER, on=s3d.Frame((0, 0, HUB_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(hub, MOUNTING_HOLE_DIAMETER, on=s3d.Frame((0, 0, HUB_LENGTH + SKIRT_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, IMPELLER_DIAMETER / 2 - RIB_THICKNESS / 2), z=HUB_LENGTH + (SKIRT_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(hub, ribs)