import sand3d as s3d
import math

FLAT_ACROSS = 20.0
HEIGHT = 12.0
THREAD_DIA = 6.0
THREAD_DEPTH = 8.0
SOCKET_FLAT = 12.0
SOCKET_DEPTH = 4.0
CHAMFER = 0.8
FILLET_RADIUS = 0.5
SLOT_WIDTH = 2.0
SLOT_LENGTH = 6.0
SLOT_OFFSET = 8.0
SLOT_DEPTH = 2.5

body = s3d.extrude("Nut", s3d.polygon(6, FLAT_ACROSS), HEIGHT)
s3d.chamfer(body, CHAMFER, edges="top")
s3d.chamfer(body, FILLET_RADIUS, edges="bottom")
s3d.hole(body, THREAD_DIA, depth=THREAD_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.polygon(6, SOCKET_FLAT), depth=SOCKET_DEPTH, on=body.face("top"))
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH), on=s3d.grid(2, 1, SLOT_OFFSET))
s3d.cut(body, s3d.at(slots, z=0))