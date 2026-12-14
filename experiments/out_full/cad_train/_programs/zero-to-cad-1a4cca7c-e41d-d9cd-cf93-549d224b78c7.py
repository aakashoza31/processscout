import sand3d as s3d

BLOCK_WIDTH = 80
BLOCK_DEPTH = 50
BLOCK_HEIGHT = 20
SOCKET_WIDTH = 30
SOCKET_DEPTH = 20
SOCKET_HEIGHT = 15
HOLE_DIAMETER = 10
HOLE_DEPTH = 12
RIB_WIDTH = 5
RIB_HEIGHT = 20
EDGE_CHAMFER = 1.5

base = s3d.extrude("XMountBlock", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH, chamfer=EDGE_CHAMFER), BLOCK_HEIGHT)
front = s3d.Frame((0, -BLOCK_DEPTH / 2, BLOCK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.pocket(base, s3d.rect(SOCKET_WIDTH, BLOCK_HEIGHT + 2 * EDGE_CHAMFER + 2), depth=SOCKET_HEIGHT + EDGE_CHAMFER + 1, on=front)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=base.face("top"))