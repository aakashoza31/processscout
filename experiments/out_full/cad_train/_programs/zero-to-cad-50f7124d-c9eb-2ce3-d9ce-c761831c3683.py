import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 15.0
CHAMFER_SIZE = 1.0

outer_width = SOCKET_WIDTH + 2 * RIB_THICKNESS
outer_depth = SOCKET_DEPTH + 2 * RIB_THICKNESS
flange = s3d.box("Socket", outer_width, outer_depth, RIB_HEIGHT)
upper = s3d.at(s3d.box("Upper socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT - RIB_HEIGHT), x=RIB_THICKNESS, y=RIB_THICKNESS, z=RIB_HEIGHT)
s3d.chamfer(upper, CHAMFER_SIZE, edges="top")
s3d.join(flange, upper)
s3d.hole(flange, HOLE_DIAMETER, on=(RIB_THICKNESS, RIB_THICKNESS))