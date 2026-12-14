import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = KNOB_RADIUS + 15.0
KNOB_SHAFT_RADIUS = 12.0
KNOB_SHAFT_HEIGHT = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOTS_COUNT = 8
CENTRAL_HOLE_RADIUS = 5.0
TOP_CHAMFER = 2.0
body = s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", KNOB_SHAFT_RADIUS * 2, KNOB_SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(body, shaft)
s3d.hole(body, CENTRAL_HOLE_RADIUS * 2)
slot = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), KNOB_HEIGHT + KNOB_SHAFT_HEIGHT + TOP_CHAMFER * 2)
slot = s3d.at(slot, z=-(TOP_CHAMFER + 2.0))
slots = s3d.at(slot, on=s3d.ring(SLOTS_COUNT, KNOB_SHAFT_RADIUS + SLOT_LENGTH / 2))
s3d.cut(body, slots)
s3d.chamfer(body, TOP_CHAMFER, edges="top")