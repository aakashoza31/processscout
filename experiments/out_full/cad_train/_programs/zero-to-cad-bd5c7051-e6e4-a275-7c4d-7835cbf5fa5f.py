import sand3d as s3d

BODY_WIDTH = 60
BODY_DEPTH = 60
BODY_HEIGHT = 30
CHAMFER = 2
SOCKET_DIAMETER = 20
SOCKET_DEPTH = 20
INSERT_RADIUS = 8
INSERT_DEPTH = 15
RIB_OUTER_RADIUS = 30
RIB_INNER_RADIUS = 18
RIB_HEIGHT = 5

body = s3d.extrude("SocketBody", s3d.rect(BODY_WIDTH, BODY_DEPTH, chamfer=CHAMFER), BODY_HEIGHT)
s3d.hole(body, SOCKET_DIAMETER, depth=SOCKET_DEPTH)
insert = s3d.at(s3d.cylinder("Insert", INSERT_RADIUS * 2, INSERT_DEPTH), z=BODY_HEIGHT - SOCKET_DEPTH)
rib_outer = s3d.at(s3d.cylinder("RibOuter", RIB_OUTER_RADIUS * 2, RIB_HEIGHT), z=BODY_HEIGHT)
rib_inner = s3d.at(s3d.cylinder("RibInner", RIB_INNER_RADIUS * 2, RIB_HEIGHT), z=BODY_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(body, rib)