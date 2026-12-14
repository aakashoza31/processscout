import sand3d as s3d

BASE_HEIGHT = 5.0
SHOULDER_HEIGHT = 5.0
FLANGE_HEIGHT = 3.0
BASE_RADIUS = 25.0
FLANGE_RADIUS = 32.0
CENTRAL_SHAFT_RADIUS = 8.0
CENTRAL_SHAFT_LENGTH = 6.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 4.0
EDGE_CHAMFER = 1.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 10.0
SLOT_THICKNESS = 4.0
SLOT_OFFSET = 0.5

base_top = BASE_HEIGHT
shoulder_top = BASE_HEIGHT + SHOULDER_HEIGHT
flange_top = shoulder_top + FLANGE_HEIGHT
shaft_top = flange_top + CENTRAL_SHAFT_LENGTH
body = s3d.revolve("Knob", [(0, base_top), (BASE_RADIUS - EDGE_CHAMFER, base_top), (BASE_RADIUS, base_top + EDGE_CHAMFER), (BASE_RADIUS, shoulder_top), (FLANGE_RADIUS, shoulder_top), (FLANGE_RADIUS, flange_top), (CENTRAL_SHAFT_RADIUS, flange_top), (CENTRAL_SHAFT_RADIUS, shaft_top), (0, shaft_top)])
slot_center_x = FLANGE_RADIUS - SLOT_WIDTH / 2 - SLOT_OFFSET
cutter = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_THICKNESS, SLOT_WIDTH), x=slot_center_x, z=shoulder_top + FLANGE_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(body, cutter)