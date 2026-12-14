import sand3d as s3d
import math

HEAD_RADIUS = 5.0
HEAD_DEPTH = 6.0
SHAFT_RADIUS = 3.0
SHAFT_DEPTH = 12.0
SOCKET_SIDE = 2.5
SOCKET_RADIUS = 5.0 / math.sqrt(3.0)
OVERLAP = 0.1

head = s3d.at(s3d.cylinder("Head", 2 * HEAD_RADIUS, HEAD_DEPTH), z=SHAFT_DEPTH)
shaft = s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_DEPTH + OVERLAP)
s3d.join(head, shaft)
socket = s3d.at(s3d.extrude("HexSocket", s3d.polygon(6, 2 * SOCKET_RADIUS), HEAD_DEPTH), z=SHAFT_DEPTH, rz=180)
s3d.cut(head, socket)