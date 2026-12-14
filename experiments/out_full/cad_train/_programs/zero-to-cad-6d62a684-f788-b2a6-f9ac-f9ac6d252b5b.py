import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 12.0
CHAMFER = 1.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 3.0
SOCKET_WIDTH = 70.0
SOCKET_DEPTH = 50.0
SOCKET_HEIGHT = 8.0
INNER_FILLET = 0.5

base = s3d.box("XMountSocket", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.poly([(-SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2), (SOCKET_WIDTH / 2, -SOCKET_DEPTH / 2), (SOCKET_WIDTH / 2, SOCKET_DEPTH / 2), (-SOCKET_WIDTH / 2 + CHAMFER, SOCKET_DEPTH / 2), (-SOCKET_WIDTH / 2, SOCKET_DEPTH / 2 - CHAMFER)])
cutter = s3d.extrude("socket cavity", cavity, SOCKET_HEIGHT, on=s3d.Frame((0, 0, OUTER_HEIGHT - SOCKET_HEIGHT)))
s3d.cut(base, cutter)
rib_x = s3d.at(s3d.box("X rib", 2 * RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=0)
rib_y = s3d.at(s3d.box("Y rib", RIB_THICKNESS, 2 * RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.join(base, rib_x, rib_y)