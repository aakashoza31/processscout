import sand3d as s3d

KNOB_RADIUS = 35.0
KNOB_HEIGHT = 30.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 10.0
KNURL_WIDTH = 3.0
KNURL_DEPTH = 2.0
KNURL_COUNT = 12
SET_SCREW_RADIUS = 1.5
SET_SCREW_OFFSET = 5.0
CHAMFER_DISTANCE = 0.5

knob = s3d.cylinder("Base", 2 * KNOB_RADIUS, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.fillet(shaft, CHAMFER_DISTANCE, edges="top")
s3d.join(knob, shaft)
notch = s3d.box("Knurl pocket", KNURL_WIDTH, KNURL_DEPTH, KNOB_HEIGHT + 2 * CHAMFER_DISTANCE)
notches = s3d.at(notch, x=KNOB_RADIUS - KNURL_DEPTH / 2, on=s3d.ring(KNURL_COUNT, 0))
s3d.cut(knob, notches)