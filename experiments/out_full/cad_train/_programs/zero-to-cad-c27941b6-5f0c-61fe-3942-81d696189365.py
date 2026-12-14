import sand3d as s3d
import math
PIPE_LENGTH = 80.0
PIPE_OD = 30.0
WALL_THICKNESS = 2.0
CHANNEL_WIDTH = 6.0
CHANNEL_HEIGHT = 12.0
SOCKET_DIA = 12.0
SOCKET_DEPTH = 15.0
CHAMFER_DIST = 0.5

pipe = s3d.at(s3d.cylinder("pipe", PIPE_OD, PIPE_LENGTH), z=SOCKET_DEPTH)
s3d.hole(pipe, PIPE_OD - 2 * WALL_THICKNESS, depth=PIPE_LENGTH - WALL_THICKNESS)
socket = s3d.cylinder("socket", SOCKET_DIA, SOCKET_DEPTH)
s3d.join(pipe, socket)
s3d.chamfer(pipe, CHAMFER_DIST, angle=30)