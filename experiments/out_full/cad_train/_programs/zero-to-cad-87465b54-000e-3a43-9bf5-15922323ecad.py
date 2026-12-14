import sand3d as s3d
KNOB_DIAMETER = 40.0
KNOB_RADIUS = KNOB_DIAMETER / 2
KNOB_HEIGHT = 30.0
KNURL_COUNT = 12
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 7.0
SET_SCREW_HEAD_DEPTH = 2.0
CHAMFER_SIZE = 0.3
knob = s3d.cylinder("knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.hole(knob, SET_SCREW_DIAMETER)
countersink = s3d.cone("countersink", SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH, d2=SET_SCREW_DIAMETER)
countersink = s3d.at(countersink, z=KNOB_HEIGHT-SET_SCREW_HEAD_DEPTH)
s3d.cut(knob, countersink)
knurl_cutter = s3d.box("knurl cutter", KNURL_WIDTH, KNURL_WIDTH/2, KNOB_RADIUS+KNURL_DEPTH)
knurl_cutter = s3d.at(knurl_cutter, z=KNOB_HEIGHT-KNURL_DEPTH)
s3d.cut(knob, s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, KNOB_RADIUS-KNURL_WIDTH/2)))
s3d.chamfer(knob, CHAMFER_SIZE, angle=10)
