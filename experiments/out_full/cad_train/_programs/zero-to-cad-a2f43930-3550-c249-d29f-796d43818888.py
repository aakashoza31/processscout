import sand3d as s3d

D_shank = 30.0
L_shank = 60.0
D_shoulder = 45.0
L_shoulder = 20.0
TRANSITION_LEN = 5.0
D_bore = 15.0
TIP_CHAMFER = 2.0
HEX_SOCKET_ACROSS = 15.0
HEX_SOCKET_DEPTH = 8.0
HEX_SOCKET_OFFSET = 10.0
SIDE_HOLE_DIAMETER = 6.0
SIDE_HOLE_OFFSET = 30.0

body = s3d.revolve("Body", [(D_shank / 2 - TIP_CHAMFER, 0), (D_shank / 2, TIP_CHAMFER), (D_shank / 2, L_shank), (D_shoulder / 2, L_shank + TRANSITION_LEN), (D_shoulder / 2, L_shank + L_shoulder), (D_bore / 2, L_shank + L_shoulder), (D_bore / 2, TIP_CHAMFER), (D_bore / 2 + TIP_CHAMFER, 0)])