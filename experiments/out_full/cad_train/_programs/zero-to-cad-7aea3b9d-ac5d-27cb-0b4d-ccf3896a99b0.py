import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = 12.0
KNURL_WIDTH = 4.0
KNURL_DEPTH = 2.0
KNURL_COUNT = 24
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 6.0
SET_SCREW_OFFSET = 12.0
CHAMFER_SIZE = 1.0

body = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.chamfer(shaft, CHAMFER_SIZE, angle=45)
s3d.join(body, shaft)
knurl_cutter = s3d.box("KnurlCut", KNURL_WIDTH, KNURL_DEPTH, KNOB_HEIGHT + 2 * CHAMFER_SIZE)
knurl_cuts = s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, KNOB_OUTER_RADIUS - KNURL_DEPTH / 2), z=-CHAMFER_SIZE)
s3d.cut(body, knurl_cuts)
s3d.hole(body, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=body.face("top").move(x=SET_SCREW_OFFSET))