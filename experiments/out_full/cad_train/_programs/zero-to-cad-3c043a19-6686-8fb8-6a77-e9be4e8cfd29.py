import sand3d as s3d
import math

GEAR_OUTER_DIA = 80.0
GEAR_INNER_DIA = 50.0
GEAR_THICKNESS = 15.0
FLANGE_HEIGHT = 8.0
FLANGE_EXTRA = 10.0
TOOTH_COUNT = 30
TOOTH_WIDTH = 2.0
TOOTH_HEIGHT = 4.0
TOOTH_DEPTH = 6.0
HEX_FLAT_DISTANCE = 6.0
HEX_SOCKET_DEPTH = 8.0
CHAMFER_SIZE = 0.5

body = s3d.cylinder("gear_body", GEAR_OUTER_DIA, GEAR_THICKNESS)
flange = s3d.at(s3d.cylinder("flange", GEAR_OUTER_DIA + 2 * FLANGE_EXTRA, FLANGE_HEIGHT), z=GEAR_THICKNESS)
s3d.join(body, flange)
slots = s3d.at(s3d.box("tooth_slot", TOOTH_WIDTH, TOOTH_HEIGHT, 2 * TOOTH_DEPTH), on=s3d.ring(TOOTH_COUNT, GEAR_INNER_DIA / 2 + TOOTH_DEPTH / 2), z=GEAR_THICKNESS + FLANGE_HEIGHT - 1.5 * TOOTH_DEPTH)
s3d.cut(body, slots)
socket = s3d.extrude("hex_socket", s3d.polygon(6, HEX_FLAT_DISTANCE / math.sqrt(3)), HEX_SOCKET_DEPTH)
s3d.chamfer(socket, CHAMFER_SIZE, edges="side")
socket = s3d.at(socket, z=GEAR_THICKNESS + FLANGE_HEIGHT - HEX_SOCKET_DEPTH, rz=30)
s3d.cut(body, socket)