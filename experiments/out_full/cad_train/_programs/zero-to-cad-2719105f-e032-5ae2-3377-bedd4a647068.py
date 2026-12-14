import sand3d as s3d

INNER_DIAMETER = 10.0
OUTER_DIAMETER = 30.0
WAVE_HEIGHT = 8.0
NUMBER_OF_WAVES = 5
EDGE_CHAMFER = 0.5
SOCKET_WIDTH = 20.0
SOCKET_DEPTH = 4.0
SOCKET_HEIGHT = 4.0
RIM_THICKNESS = 1.5
RIM_INTERPENETRATION = 0.3
RIM_HEIGHT = 2.0

inner_r = INNER_DIAMETER / 2
outer_r = OUTER_DIAMETER / 2
total_len = NUMBER_OF_WAVES * WAVE_HEIGHT
profile = [(0, 0), (inner_r, 0), (outer_r, WAVE_HEIGHT / 2), (inner_r, WAVE_HEIGHT), (outer_r, 1.5 * WAVE_HEIGHT), (inner_r, 2 * WAVE_HEIGHT), (outer_r, 2.5 * WAVE_HEIGHT), (inner_r, 3 * WAVE_HEIGHT), (outer_r, 3.5 * WAVE_HEIGHT), (inner_r, 4 * WAVE_HEIGHT), (outer_r, 4.5 * WAVE_HEIGHT), (inner_r, total_len), (0, total_len)]
spring = s3d.revolve("WaveSpring", profile)
s3d.chamfer(spring, EDGE_CHAMFER, edges="all", angle=1)
socket = s3d.at(s3d.box("SocketCutter", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), x=outer_r - SOCKET_DEPTH / 2, z=total_len / 2 - SOCKET_HEIGHT / 2)
s3d.cut(spring, socket)
rim = s3d.tube("Rim", 2 * (outer_r + RIM_THICKNESS), 2 * (outer_r - RIM_INTERPENETRATION), RIM_HEIGHT)
rim = s3d.at(rim, z=total_len / 2 - RIM_HEIGHT / 2)
s3d.join(spring, rim)
