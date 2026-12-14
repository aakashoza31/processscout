import sand3d as s3d
import math
OUTER_DIAMETER = 31.75
BODY_LENGTH = 50.8
BORE_DIAMETER = 25.654
BORE_DEPTH = 38.1
SOCKET_ACROSS_FLATS = 12.827
SOCKET_DEPTH = 12.7
SIDE_HOLE_DIAMETER = 6.75
SIDE_HOLE_POSITION = -12.7
body = s3d.at(s3d.cylinder("body", OUTER_DIAMETER, BODY_LENGTH), ry=90, x=-BODY_LENGTH / 2, z=OUTER_DIAMETER / 2)
s3d.hole(body, BORE_DIAMETER, depth=BORE_DEPTH, on=s3d.Frame((BODY_LENGTH / 2, 0, OUTER_DIAMETER / 2), normal=(1, 0, 0)))
socket = s3d.extrude("socket", s3d.polygon(6, SOCKET_ACROSS_FLATS / math.cos(math.pi / 6)), SOCKET_DEPTH, on=s3d.Frame((-BORE_DEPTH / 2, 0, OUTER_DIAMETER / 2), normal=(1, 0, 0)))
s3d.cut(body, socket)
side_tool = s3d.at(s3d.cylinder("side_tool", SIDE_HOLE_DIAMETER, OUTER_DIAMETER * 2), x=SIDE_HOLE_POSITION, y=0, z=OUTER_DIAMETER / 2)
s3d.cut(body, side_tool)