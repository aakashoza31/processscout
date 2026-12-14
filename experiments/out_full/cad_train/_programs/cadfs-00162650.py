import sand3d as s3d

OUTER_DIAMETER = 19.05
BODY_LENGTH = 45.72
SOCKET_SIDE = 7.62
SOCKET_DEPTH = 25.4
FRONT_EXTENSION = OUTER_DIAMETER / 2

body = s3d.transform(s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH), rx=-90, y=0, z=OUTER_DIAMETER / 2)
socket = s3d.transform(s3d.extrude("SquareSocket", s3d.rect(SOCKET_SIDE, SOCKET_SIDE), SOCKET_DEPTH + FRONT_EXTENSION), rx=-90, y=-FRONT_EXTENSION, z=OUTER_DIAMETER / 2)
s3d.cut(body, socket)