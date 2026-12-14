import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 30.0
SHAFT_RADIUS = 7.0
SHAFT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 3.0
FILLET_RADIUS = 0.8

knob = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=-SHAFT_LENGTH)
s3d.join(knob, shaft)
s3d.fillet(knob, FILLET_RADIUS, edges="top")
slot = s3d.at(s3d.box("side slot tool", SLOT_DEPTH + 1.0, SLOT_WIDTH, SLOT_WIDTH), x=KNOB_OUTER_RADIUS - SLOT_DEPTH / 2, y=0, z=KNOB_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(knob, slot)