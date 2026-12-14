import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
PLATE_CORNER_FILLET = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_COUNT = 3
SLOT_SPACING = 15.0
SLOT_OFFSET_FROM_FRONT = 12.0
SLOT_CHAMFER = 0.5
SOCKET_WIDTH = 20.0
SOCKET_HEIGHT = 10.0
SOCKET_DEPTH = 6.0
SOCKET_CHAMFER = 0.6
SOCKET_OFFSET_Y = -15.0

plate = s3d.extrude("ClampingPlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=PLATE_CORNER_FILLET), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(SOCKET_WIDTH, SOCKET_HEIGHT), depth=SOCKET_DEPTH, on=s3d.Frame((0, SOCKET_OFFSET_Y, PLATE_THICKNESS)))
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2 * PLATE_THICKNESS)
slot_tool = s3d.at(slot_tool, z=-PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, x=0, y=15), s3d.at(s3d.copy(slot_tool), x=0, y=36), s3d.at(s3d.copy(slot_tool), x=0, y=57))