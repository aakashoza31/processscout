import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_BASE_HEIGHT = 10.0
KNOB_MID_RADIUS = 22.0
KNOB_MID_HEIGHT = 8.0
KNOB_TOP_RADIUS = 15.0
KNOB_TOP_HEIGHT = 6.0
SHAFT_RADIUS = 6.0
SHAFT_LENGTH = 20.0
INDICATOR_SLOT_LENGTH = 25.0
INDICATOR_SLOT_WIDTH = 4.0
SLOT_DEPTH = 2.0
HOLE_RADIUS = 3.0
TOP_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_BASE_HEIGHT)
mid = s3d.at(s3d.cylinder("Mid", KNOB_MID_RADIUS * 2, KNOB_MID_HEIGHT), z=KNOB_BASE_HEIGHT)
s3d.join(base, mid)
top_z = KNOB_BASE_HEIGHT + KNOB_MID_HEIGHT + KNOB_TOP_HEIGHT
top = s3d.at(s3d.cylinder("Top", KNOB_TOP_RADIUS * 2, KNOB_TOP_HEIGHT), z=KNOB_BASE_HEIGHT + KNOB_MID_HEIGHT)
s3d.join(base, top)
s3d.pocket(base, s3d.rect(INDICATOR_SLOT_LENGTH, INDICATOR_SLOT_WIDTH), depth=SLOT_DEPTH, on=base.face("top"))
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=top_z)
s3d.fillet(shaft, TOP_FILLET_RADIUS, edges="top")
s3d.join(base, shaft)
s3d.hole(base, HOLE_RADIUS * 2)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")