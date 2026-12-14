import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 22.0
KNOB_HEIGHT = 30.0
KNOB_BASE_THICKNESS = 4.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 6.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_HEAD_DIAMETER = 6.0
SET_SCREW_ANGLE = 82.0
KNURL_COUNT = 12
KNURL_RADIUS = 2.0
KNURL_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.8

base = s3d.cylinder("knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, shaft)
knurls = s3d.at(s3d.cylinder("knurl", KNURL_RADIUS * 2, KNURL_HEIGHT), z=KNOB_HEIGHT - KNURL_HEIGHT / 2)
knurls = s3d.at(knurls, on=s3d.ring(KNURL_COUNT, KNOB_OUTER_RADIUS))
s3d.join(base, knurls)
s3d.hole(base, SET_SCREW_DIAMETER, csk=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_ANGLE), on=s3d.Frame((KNOB_OUTER_RADIUS, 0, KNOB_HEIGHT / 2), normal=(1, 0, 0)))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=20)