import sand3d as s3d
import math

KNOB_DIAMETER = 40.0
KNOB_RADIUS = KNOB_DIAMETER / 2.0
KNOB_HEIGHT = 25.0
SOCKET_ACROSS_FLAT = 14.0
SOCKET_RADIUS = SOCKET_ACROSS_FLAT / math.sqrt(3)
SOCKET_DEPTH = 6.0
RIB_COUNT = 8
RIB_THICKNESS = 2.0
RIB_EXTRUDE = 2.0
RIB_HEIGHT = KNOB_HEIGHT * 0.7
FILLET_RADIUS = 2.0

body = s3d.revolve("Knob", [(0, 0), (KNOB_RADIUS - FILLET_RADIUS, 0), (KNOB_RADIUS, FILLET_RADIUS), (KNOB_RADIUS, KNOB_HEIGHT), (0, KNOB_HEIGHT)])
socket = s3d.extrude("Socket tool", s3d.polygon(6, SOCKET_RADIUS), SOCKET_DEPTH + 1)
socket = s3d.at(socket, z=KNOB_HEIGHT - SOCKET_DEPTH)
s3d.cut(body, socket)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_EXTRUDE, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, KNOB_RADIUS + RIB_THICKNESS / 4))
s3d.join(body, ribs)
