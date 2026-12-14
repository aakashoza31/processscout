import sand3d as s3d

KNOB_BASE_RADIUS = 35.0
BASE_THICKNESS = 5.0
KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 20.0
KEY_SLOT_DEPTH = 4.0
KEY_SLOT_HEIGHT = 8.0

base = s3d.cylinder("Base", 2 * KNOB_BASE_RADIUS, BASE_THICKNESS)
knob = s3d.at(s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT), z=BASE_THICKNESS)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=BASE_THICKNESS + KNOB_HEIGHT)
s3d.join(base, knob, shaft)
slot_frame = s3d.Frame((SHAFT_RADIUS - KEY_SLOT_DEPTH / 2, 0, BASE_THICKNESS + KNOB_HEIGHT + SHAFT_LENGTH / 2), normal=(0, -1, 0), up=(0, 0, 1))
slot_tool = s3d.extrude("Key slot cutter", s3d.slot(KEY_SLOT_HEIGHT, KEY_SLOT_DEPTH), KEY_SLOT_DEPTH, on=slot_frame)
s3d.cut(base, slot_tool)