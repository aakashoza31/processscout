import sand3d as s3d

OUTER_DIA = 80.0
CAP_HEIGHT = 20.0
LIP_HEIGHT = 5.0
INNER_DIA = 40.0
LIP_THICKNESS = 2.0
BLIND_HOLE_DIA = 10.0
BLIND_HOLE_DEPTH = 12.0
HEX_SIDE = 12.0
HEX_DEPTH = 6.0
CHAMFER_SIZE = 0.8
OUTER_FILLET = 2.0
BODY_HEIGHT = CAP_HEIGHT - LIP_HEIGHT
RIB_THICK = 2.0
RIB_LEN = INNER_DIA / 2 + LIP_THICKNESS - 1.0
RIB_HEIGHT = 3.0

body = s3d.cylinder("Body", OUTER_DIA, BODY_HEIGHT)
lip = s3d.at(s3d.tube("Lip", INNER_DIA + 2 * LIP_THICKNESS, INNER_DIA, LIP_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, lip)
s3d.hole(body, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=(0, 0, CAP_HEIGHT))
hex_socket = s3d.extrude("HexSocket", s3d.polygon(6, 2 * HEX_SIDE), HEX_DEPTH + LIP_HEIGHT)
hex_socket = s3d.at(hex_socket, z=CAP_HEIGHT - HEX_DEPTH - LIP_HEIGHT)
hex_socket = s3d.chamfer(hex_socket, CHAMFER_SIZE, edges="side")
s3d.cut(body, hex_socket)
rib_x = s3d.box("RibX", RIB_LEN, RIB_THICK, RIB_HEIGHT)
rib_y = s3d.box("RibY", RIB_THICK, RIB_LEN, RIB_HEIGHT)
ribs = s3d.at([rib_x, rib_y], z=BODY_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(body, ribs)
