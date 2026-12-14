import sand3d as s3d

OUTER_WIDTH = 40.0
OUTER_DEPTH = 30.0
OUTER_HEIGHT = 12.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
SOCKET_RADIUS = 5.0
SOCKET_LENGTH = 25.0
INTERIOR_FILLET_RADIUS = 1.0
SET_SCREW_DIAMETER = 2.0
SET_SCREW_DEPTH = 6.0
SET_SCREW_OFFSET = 5.0

part = s3d.box("XMountSocket", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
rib = s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, OUTER_WIDTH - RIB_SPACING, OUTER_DEPTH - RIB_SPACING), z=OUTER_HEIGHT - 0.01)
part = s3d.join(part, ribs)
socket = s3d.cylinder("socket_tool", SOCKET_RADIUS * 2, SOCKET_LENGTH - INTERIOR_FILLET_RADIUS)
socket = s3d.at(socket, z=OUTER_HEIGHT / 2)
end = s3d.cone("socket_end", SOCKET_RADIUS * 2, INTERIOR_FILLET_RADIUS, d2=(SOCKET_RADIUS - INTERIOR_FILLET_RADIUS) * 2)
end = s3d.at(end, z=OUTER_HEIGHT / 2 + SOCKET_LENGTH - INTERIOR_FILLET_RADIUS)
s3d.cut(part, socket, end)
screw = s3d.cylinder("screw_tool", SET_SCREW_DIAMETER, SET_SCREW_DEPTH)
screw = s3d.at(screw, x=OUTER_WIDTH / 2 - SET_SCREW_DEPTH / 2, z=OUTER_HEIGHT / 2, ry=90)
s3d.cut(part, screw)