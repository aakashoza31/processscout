import sand3d as s3d

OUTER_DIAMETER = 60
INNER_DIAMETER = 30
PIPE_LENGTH = 80
FLANGE_DIAMETER = 90
FLANGE_THICKNESS = 8
SOCKET_WIDTH = 12
SOCKET_HEIGHT = 20
SOCKET_DEPTH = 8
EDGE_RADIUS = 2
RIB_WIDTH = 6
RIB_HEIGHT = 30
RIB_DEPTH = 4
RIB_COUNT = 6

body = s3d.tube("pipe body", OUTER_DIAMETER, INNER_DIAMETER, PIPE_LENGTH)
s3d.pocket(body, s3d.rect(SOCKET_HEIGHT, SOCKET_WIDTH), depth=SOCKET_DEPTH,
           on=s3d.Frame((OUTER_DIAMETER / 2, 0, PIPE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_DEPTH / 2), z=PIPE_LENGTH / 2)
s3d.join(body, ribs)
flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
s3d.fillet(flange, EDGE_RADIUS, edges=("top", "bottom"))
flange = s3d.at(flange, z=PIPE_LENGTH)
s3d.join(body, flange)