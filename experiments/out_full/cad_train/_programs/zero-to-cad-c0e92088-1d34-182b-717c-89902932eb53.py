import sand3d as s3d
SOCKET_WIDTH = 80
SOCKET_DEPTH = 80
SOCKET_HEIGHT = 30
OUTER_CORNER_RADIUS = 5
INNER_RADIUS = 20
FILLET_OUTER = 2
FILLET_INNER = 1
RIB_WIDTH = 8
RIB_HEIGHT = 10
RIB_DEPTH = 15
RIB_BASE_HEIGHT = 5
socket = s3d.extrude("Socket", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, r=OUTER_CORNER_RADIUS), SOCKET_HEIGHT)
s3d.fillet(socket, FILLET_OUTER, edges="top")
s3d.fillet(socket, FILLET_INNER, edges="bottom")
s3d.hole(socket, INNER_RADIUS * 2)
rib_offset = INNER_RADIUS - RIB_WIDTH / 2 - 0.5
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
rib = s3d.at(rib, x=rib_offset, z=RIB_BASE_HEIGHT)
s3d.join(socket, rib)