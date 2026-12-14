import sand3d as s3d

OUTER_DIAMETER = 60.0
SPACER_HEIGHT = 20.0
SOCKET_DIAMETER = 30.0
SOCKET_DEPTH = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
CHAMFER = 0.8
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4
HOLE_RADIUS = 20.0

spacer = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_HEIGHT)
rib = s3d.at(s3d.cylinder("Rib", OUTER_DIAMETER + 2 * RIB_WIDTH, RIB_HEIGHT), z=SPACER_HEIGHT - RIB_HEIGHT)
s3d.join(spacer, rib)
s3d.pocket(spacer, s3d.circle(SOCKET_DIAMETER), depth=SOCKET_DEPTH, on=spacer.face("top"))
s3d.chamfer(spacer, CHAMFER)
s3d.hole(spacer, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))