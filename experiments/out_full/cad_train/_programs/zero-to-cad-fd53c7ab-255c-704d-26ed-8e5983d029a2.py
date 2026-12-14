import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 8.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 3.0
DETENT_PIN_RADIUS = 1.5
DETENT_PIN_DEPTH = 4.0
CHAMFER_DIST = 0.8

knob = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
shaft_straight_height = SHAFT_HEIGHT - CHAMFER_DIST
shaft_top_radius = SHAFT_RADIUS - CHAMFER_DIST
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, shaft_straight_height), z=KNOB_HEIGHT)
shaft_top = s3d.at(s3d.cone("Shaft chamfer", SHAFT_RADIUS * 2, CHAMFER_DIST, d2=shaft_top_radius * 2), z=KNOB_HEIGHT + shaft_straight_height)
s3d.join(shaft, shaft_top)
notch_length = KNOB_OUTER_RADIUS * 2 + 1
notch = s3d.at(s3d.box("Peripheral notch cutter", notch_length, NOTCH_DEPTH, NOTCH_WIDTH), y=-NOTCH_DEPTH / 2, z=(KNOB_HEIGHT - NOTCH_WIDTH) / 2)
s3d.cut(knob, notch)
s3d.hole(knob, DETENT_PIN_RADIUS * 2, depth=DETENT_PIN_DEPTH)