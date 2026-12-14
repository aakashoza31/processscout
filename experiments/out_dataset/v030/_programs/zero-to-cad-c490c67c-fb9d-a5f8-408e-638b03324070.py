import sand3d as s3d
OUTER_RADIUS = 30.0
OUTER_HEIGHT = 40.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 15.0
RIB_COUNT = 12
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 2.0
DETENT_DEPTH = 5.0
BASE_FILLET = 2.0
SHAFT_HOLE_RADIUS = 4.0
SHAFT_HOLE_DEPTH = 5.0
TOP_CHAMFER = 0.5
body = s3d.at(s3d.cylinder("Base", 2 * OUTER_RADIUS, OUTER_HEIGHT), z=RIB_HEIGHT / 2)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT - DETENT_DEPTH), z=OUTER_HEIGHT + RIB_HEIGHT / 2)
s3d.join(body, shaft)
s3d.hole(body, 2 * SHAFT_HOLE_RADIUS, depth=SHAFT_HOLE_DEPTH, on=body.face("bottom"))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS), z=0)
s3d.join(body, rib)
s3d.fillet(body, BASE_FILLET, edges="bottom")
s3d.chamfer(body, TOP_CHAMFER, angle=30)