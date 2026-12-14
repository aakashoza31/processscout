import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 45.0
SOCKET_HEIGHT = 30.0
RIB_COUNT = 8
RIB_THICKNESS = 3.0
RIB_WIDTH = 5.0
PIN_HOLE_DIAMETER = 10.0
OUTER_CHAMFER = 2.0

body = s3d.extrude("XMountSocket", s3d.circle(OUTER_DIAMETER), SOCKET_HEIGHT)
body = s3d.at(body, z=SOCKET_HEIGHT / 2)
s3d.hole(body, INNER_DIAMETER)
s3d.chamfer(body, OUTER_CHAMFER, edges="top", angle=45)
rib = s3d.box("rib", RIB_THICKNESS + 0.5, RIB_WIDTH, SOCKET_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2 - RIB_THICKNESS / 2 + 0.25))
s3d.join(body, ribs)