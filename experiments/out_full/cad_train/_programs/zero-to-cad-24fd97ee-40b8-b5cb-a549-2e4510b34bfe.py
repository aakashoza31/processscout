import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 20
WALL_THICKNESS = 10
SOCKET_HEIGHT = 40
PAD_RADIUS = 12
PAD_THICKNESS = 5
PAD_DEPTH = 3
HOLE_DIAMETER = 6
HOLE_DEPTH = 20
CHAMFER = 1

socket = s3d.tube("XMountSocket", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, SOCKET_HEIGHT)
s3d.pocket(socket, s3d.rect(2 * PAD_RADIUS, PAD_THICKNESS), depth=PAD_DEPTH, on=s3d.Frame((OUTER_RADIUS - PAD_DEPTH / 2, 0, PAD_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(socket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((OUTER_RADIUS - WALL_THICKNESS / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))