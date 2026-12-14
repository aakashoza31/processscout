import sand3d as s3d
import math

KNOB_RADIUS = 25.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 12.0
RIB_COUNT = 10
RIB_WIDTH = 2.0
CUT_WIDTH = 2.0
SET_SCREW_RADIUS = 2.0
SET_SCREW_DEPTH = 6.0
SET_SCREW_ANGLE = 30.0
CHAMFER_DIST = 0.8
CUT_LENGTH = KNOB_RADIUS * 2 + 5
CUT_HEIGHT = KNOB_HEIGHT + 5
CUT_BOTTOM = -2.5
CUT_CENTER_Z = CUT_BOTTOM + CUT_HEIGHT / 2
CUTTER_EXTRA_DEPTH = 2.0
SCREW_X = (KNOB_RADIUS - SET_SCREW_DEPTH) * math.cos(math.radians(SET_SCREW_ANGLE))
SCREW_Y = (KNOB_RADIUS - SET_SCREW_DEPTH) * math.sin(math.radians(SET_SCREW_ANGLE))

knob = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
slot = s3d.at(s3d.extrude("Radial gap cutter", s3d.rect(CUT_LENGTH, CUT_WIDTH), CUT_HEIGHT + CUTTER_EXTRA_DEPTH), z=CUT_BOTTOM)
knob = s3d.cut(knob, s3d.at(slot, on=s3d.ring(RIB_COUNT, 0)))
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
knob = s3d.join(knob, shaft)
s3d.hole(knob, SET_SCREW_RADIUS * 2, depth=SET_SCREW_DEPTH + CUTTER_EXTRA_DEPTH, on=s3d.Frame((SCREW_X, SCREW_Y, KNOB_HEIGHT)))