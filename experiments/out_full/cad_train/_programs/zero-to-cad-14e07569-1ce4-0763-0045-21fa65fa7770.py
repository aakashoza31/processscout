import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 15.0
VENT_WIDTH = 40.0
VENT_DEPTH = 20.0
VENT_HEIGHT = 5.0
CLEARANCE = 0.5
RIB_WIDTH = VENT_WIDTH - 2 * CLEARANCE
RIB_DEPTH = VENT_DEPTH - 2 * CLEARANCE
RIB_HEIGHT = VENT_HEIGHT - 1.0
RIB_FILLET_RADIUS = 0.8
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
EDGE_CHAMFER = 1.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
s3d.pocket(base, s3d.rect(VENT_WIDTH, VENT_DEPTH), depth=VENT_HEIGHT, on=base.face("top"))
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.fillet(rib, RIB_FILLET_RADIUS, edges="top")
rib = s3d.at(rib, x=0, y=0, z=BASE_HEIGHT - VENT_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom")