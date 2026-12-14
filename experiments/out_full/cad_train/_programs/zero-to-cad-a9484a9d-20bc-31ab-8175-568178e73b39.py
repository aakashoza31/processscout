import sand3d as s3d

KNOB_WIDTH = 80.0
KNOB_HEIGHT = 25.0
KNOB_THICKNESS = 12.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
SOCKET_WIDTH = 12.0
SOCKET_DEPTH = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0
HOLE_OFFSET_Y = 8.0
CUTTER_EXTRA_DEPTH = KNOB_THICKNESS
CUTTER_BOTTOM_Z = KNOB_THICKNESS - WALL_THICKNESS
HOLE_CUTTER_DEPTH = KNOB_THICKNESS + CUTTER_EXTRA_DEPTH

body = s3d.extrude("knob_body", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_THICKNESS)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")

socket_rect = s3d.box("socket_rectangle", SOCKET_WIDTH, SOCKET_DEPTH, CUTTER_EXTRA_DEPTH)
socket_rect = s3d.at(socket_rect, y=-SOCKET_DEPTH / 2, z=CUTTER_BOTTOM_Z)
s3d.cut(body, socket_rect)
socket_round = s3d.cylinder("socket_round_end", SOCKET_WIDTH, CUTTER_EXTRA_DEPTH)
socket_round = s3d.at(socket_round, y=SOCKET_DEPTH / 2, z=CUTTER_BOTTOM_Z)
s3d.cut(body, socket_round)

slot = s3d.box("sliding_slot", SLOT_WIDTH, SLOT_LENGTH, CUTTER_EXTRA_DEPTH)
slot = s3d.at(slot, x=KNOB_WIDTH / 2 - WALL_THICKNESS / 2, z=CUTTER_BOTTOM_Z)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y), depth=HOLE_CUTTER_DEPTH)
