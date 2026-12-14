import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_HEIGHT = 10.0
SOCKET_WIDTH = 40.0
SOCKET_HEIGHT = 50.0
SOCKET_DEPTH = 8.0
ENTRANCE_CHAMFER = 1.5
INNER_FILLET = 1.0
RELIEF_WIDTH = 10.0
RELIEF_HEIGHT = 20.0
RELIEF_DEPTH = 4.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
socket = s3d.box("Socket cutter", SOCKET_WIDTH, SOCKET_DEPTH + PLATE_HEIGHT, SOCKET_HEIGHT + PLATE_HEIGHT)
socket = s3d.at(socket, y=-PLATE_DEPTH / 2 + (SOCKET_DEPTH + PLATE_HEIGHT) / 2, z=-PLATE_HEIGHT / 2)
s3d.cut(plate, socket)
s3d.chamfer(plate, ENTRANCE_CHAMFER, edges="all", angle=30)
relief = s3d.box("Side relief cutter", PLATE_HEIGHT + RELIEF_DEPTH, RELIEF_WIDTH, RELIEF_DEPTH)
relief = s3d.at(relief, x=PLATE_WIDTH / 2 - (PLATE_HEIGHT + RELIEF_DEPTH) / 2, z=RELIEF_HEIGHT / 2 - RELIEF_DEPTH / 2)
s3d.cut(plate, relief)