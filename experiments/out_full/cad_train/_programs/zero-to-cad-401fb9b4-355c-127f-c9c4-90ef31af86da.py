import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_DEPTH = 60.0
BRACKET_HEIGHT = 12.0
WALL_THICKNESS = 4.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_HEIGHT = BRACKET_HEIGHT
RIB_THICKNESS = 10.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 12.0

bracket = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_DEPTH, BRACKET_HEIGHT)
socket_y = -BRACKET_DEPTH / 2 + WALL_THICKNESS + SOCKET_DEPTH / 2
socket_tool = s3d.at(s3d.box("Socket cutter", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), y=socket_y, z=-SOCKET_HEIGHT / 2)
s3d.cut(bracket, socket_tool)
rib_x = -BRACKET_WIDTH / 2 + RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=rib_x, z=-RIB_HEIGHT / 2)
s3d.join(bracket, rib)
s3d.chamfer(bracket, CHAMFER_SIZE, edges="top")