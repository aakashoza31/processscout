import sand3d as s3d

BODY_DIAMETER = 70
BODY_LENGTH = 30
HUB_DIAMETER = 30
HUB_HEIGHT = 12
RIB_WIDTH = 5
RIB_HEIGHT = 10
RIB_DEPTH = 8
RIB_COUNT = 6
CHAMFER_SIZE = 1

body = s3d.cylinder("Assembly", BODY_DIAMETER, BODY_LENGTH)
hub = s3d.extrude("Hub", s3d.circle(HUB_DIAMETER), HUB_HEIGHT - CHAMFER_SIZE, on=s3d.Frame((0, 0, BODY_LENGTH - 0.01)))
hub_top = s3d.at(s3d.cone("Hub chamfer", HUB_DIAMETER, CHAMFER_SIZE, d2=HUB_DIAMETER - 2 * CHAMFER_SIZE), z=BODY_LENGTH + HUB_HEIGHT - CHAMFER_SIZE)
s3d.join(body, hub, hub_top)
rib = s3d.box("Rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, BODY_DIAMETER / 2 - RIB_DEPTH / 2).move(z=BODY_LENGTH - RIB_HEIGHT))
s3d.join(body, ribs)