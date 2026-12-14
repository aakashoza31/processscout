import sand3d as s3d

OUTER_DIAMETER = 40.0
NUT_HEIGHT = 15.0
SOCKET_DEPTH = 8.0
SOCKET_DIAMETER = 15.0
CHAMFER_DISTANCE = 1.0

body = s3d.extrude("Nut", s3d.polygon(6, OUTER_DIAMETER), NUT_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.pocket(body, s3d.polygon(6, SOCKET_DIAMETER), depth=SOCKET_DEPTH)