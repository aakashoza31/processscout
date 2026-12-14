import sand3d as s3d

LENGTH = 50
HEAD_RADIUS = 2.75
SHAFT_RADIUS = 1.5
SOCKET_RADIUS = 1.25
SOCKET_DEPTH = 2.5
CHAMFER_WIDTH = 0.5
HEAD_DEPTH = 3

head = s3d.cylinder("head", HEAD_RADIUS * 2, HEAD_DEPTH)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, LENGTH - CHAMFER_WIDTH), z=HEAD_DEPTH)
tip = s3d.at(s3d.cone("tip", SHAFT_RADIUS * 2, CHAMFER_WIDTH, d2=2 * (SHAFT_RADIUS - CHAMFER_WIDTH)), z=HEAD_DEPTH + LENGTH - CHAMFER_WIDTH)
s3d.join(head, shaft, tip)
s3d.pocket(head, s3d.polygon(6, SOCKET_RADIUS * 2), depth=SOCKET_DEPTH, on=head.face("bottom"))