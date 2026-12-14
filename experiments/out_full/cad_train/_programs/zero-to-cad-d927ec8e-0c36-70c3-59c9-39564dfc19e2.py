import sand3d as s3d

KNOB_DIAMETER = 50.0
KNOB_HEIGHT = 30.0
CHAMFER_SIZE = 2.0
KNURL_DEPTH = 2.0
KNURL_HEIGHT = 3.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_OFFSET = 12.0
KNURL_COUNT = 24

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
ridges = s3d.at(s3d.box("KnurlRidges", KNURL_HEIGHT, KNURL_DEPTH, KNOB_HEIGHT), on=s3d.ring(KNURL_COUNT, KNOB_DIAMETER / 2 - KNURL_DEPTH / 2))
s3d.join(knob, ridges)
s3d.chamfer(knob, CHAMFER_SIZE, edges="top")
s3d.hole(knob, SET_SCREW_DIAMETER, on=(SET_SCREW_OFFSET, 0))