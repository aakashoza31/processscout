import sand3d as s3d
import math

HEAD_WIDTH = 60.0
HEAD_DEPTH = 30.0
HEAD_HEIGHT = 12.0
HEAD_CHAMFER = 1.0
HEAD_SLOT_WIDTH = 8.0
HEAD_SLOT_DEPTH = 20.0
HEAD_SLOT_SPACING = 20.0
HEAD_HOLE_DIA = 4.0
HEAD_HOLE_SPACING = 25.0
SHANK_LENGTH = 40.0
SHANK_TOP_WIDTH = 12.0
SHANK_TOP_DEPTH = 12.0
SHANK_BOTTOM_WIDTH = 6.0
SHANK_BOTTOM_DEPTH = 6.0
SHANK_CHAMFER = 0.5
SOCKET_WIDTH = 28.0
SOCKET_DEPTH = 22.0
SOCKET_HEIGHT = 12.0
SOCKET_NOTCH_WIDTH = 6.0
SOCKET_NOTCH_DEPTH = 4.0
SOCKET_CHAMFER = 0.8

head = s3d.extrude("head", s3d.rect(HEAD_WIDTH, HEAD_DEPTH, chamfer=HEAD_CHAMFER), HEAD_HEIGHT)
s3d.pocket(head, s3d.rect(HEAD_SLOT_WIDTH, HEAD_SLOT_DEPTH), depth=HEAD_HEIGHT, on=s3d.Frame((0, -HEAD_DEPTH / 2 + HEAD_SLOT_SPACING, HEAD_HEIGHT)))
s3d.hole(head, HEAD_HOLE_DIA, on=[(-HEAD_WIDTH / 2 + HEAD_HOLE_SPACING, 0), (HEAD_WIDTH / 2 - HEAD_HOLE_SPACING, 0)])
socket = s3d.extrude("socket cutter", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=SOCKET_CHAMFER), SOCKET_HEIGHT)
socket = s3d.at(socket, x=-SOCKET_WIDTH / 2, y=-SOCKET_DEPTH / 2)
s3d.cut(head, socket)
notch = s3d.box("notch cutter", SOCKET_NOTCH_WIDTH, SOCKET_NOTCH_DEPTH, SOCKET_HEIGHT)
notch = s3d.at(notch, x=-SOCKET_WIDTH / 2 + SOCKET_WIDTH - SOCKET_NOTCH_WIDTH / 2, y=-SOCKET_DEPTH / 2 + SOCKET_NOTCH_DEPTH, z=-SOCKET_HEIGHT / 2)
s3d.cut(head, notch)
shank = s3d.extrude("shank", s3d.rect(SHANK_TOP_WIDTH, SHANK_TOP_DEPTH), SHANK_LENGTH, taper=math.degrees(math.atan((SHANK_TOP_WIDTH - SHANK_BOTTOM_WIDTH) / (2 * SHANK_LENGTH))))
shank = s3d.at(shank, z=HEAD_HEIGHT + SHANK_LENGTH * 0.15)
s3d.join(head, shank)
bridge = s3d.cylinder("bridge", SHANK_TOP_WIDTH, SHANK_LENGTH + 0.5)
bridge = s3d.at(bridge, z=HEAD_HEIGHT / 2 - 0.5 + HEAD_HEIGHT / 2)
s3d.join(head, bridge)