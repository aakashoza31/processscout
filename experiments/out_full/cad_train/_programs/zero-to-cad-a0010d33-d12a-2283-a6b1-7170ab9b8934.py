import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BASE_THICKNESS = 8
SOCKET_WIDTH = 45
SOCKET_DEPTH = 30
SOCKET_HEIGHT = 6
NOTCH_WIDTH = 10
NOTCH_DEPTH = 5
RIB_WIDTH = 20
RIB_DEPTH = 15
RIB_HEIGHT = 4
BOLT_DIAMETER = 5
CHAMFER = 0.5

base = s3d.box("XMountSocket", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
pocket_x = -BASE_WIDTH / 2 + SOCKET_WIDTH / 2
pocket_y = -BASE_DEPTH / 2 + SOCKET_DEPTH / 2
s3d.pocket(base, s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), depth=SOCKET_HEIGHT, on=s3d.Frame((pocket_x, pocket_y, BASE_THICKNESS)))
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, x=-SOCKET_WIDTH / 2 + RIB_WIDTH / 2, y=-SOCKET_DEPTH / 2 + RIB_DEPTH / 2, z=BASE_THICKNESS - SOCKET_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, BOLT_DIAMETER)
s3d.chamfer(base, CHAMFER, edges="top", angle=30)