import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 25.0
SHAFT_RADIUS = 12.0
SHAFT_HEIGHT = 8.0
RIB_DIAMETER = KNOB_DIAMETER + 10.0
RIB_HEIGHT = 5.0
HEX_SIDE = 15.0
HEX_DEPTH = 6.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 3.0
OVERLAP = 0.5

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
slot = s3d.at(s3d.box("Finger slot", SLOT_LENGTH, SLOT_DEPTH + 0.1, KNOB_HEIGHT + 2), y=KNOB_DIAMETER / 2 + SLOT_DEPTH / 2 - 0.05)
s3d.cut(knob, slot)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT - OVERLAP)
s3d.fillet(shaft, FILLET_RADIUS, edges="top")
s3d.join(knob, shaft)
rib = s3d.at(s3d.tube("Rib", RIB_DIAMETER, KNOB_DIAMETER - 2 * OVERLAP, RIB_HEIGHT), z=KNOB_HEIGHT - OVERLAP)
s3d.join(knob, rib)
hex_tool = s3d.at(s3d.extrude("Hex cutter", s3d.polygon(6, HEX_SIDE), HEX_DEPTH + 1), z=KNOB_HEIGHT + SHAFT_HEIGHT - HEX_DEPTH)
s3d.cut(knob, hex_tool)