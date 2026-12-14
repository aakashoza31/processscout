import sand3d as s3d
import math
KNOB_DIAMETER = 60
KNOB_HEIGHT = 20
RIDGE_HEIGHT = 8
RIDGE_WIDTH = 6
SET_SCREW_DIA = 3
SET_SCREW_DEPTH = 5
FILLET_RADIUS = 0.5
VENT_SLOT_LENGTH = 10
VENT_SLOT_WIDTH = 2
VENT_SLOT_COUNT = 6
VENT_CUT_DEPTH = 2
VENT_CUTTER_EXTRA_DEPTH = 1
EMBED_DEPTH = 0.5
body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
ridge = s3d.cylinder("ridge", RIDGE_WIDTH, RIDGE_HEIGHT)
ridge = s3d.fillet(ridge, FILLET_RADIUS, edges="bottom")
ridge = s3d.at(ridge, z=KNOB_HEIGHT - RIDGE_HEIGHT + EMBED_DEPTH)
s3d.join(body, ridge)
s3d.hole(body, SET_SCREW_DIA, depth=SET_SCREW_DEPTH, on=(0, KNOB_DIAMETER / 4, KNOB_HEIGHT))
vent = s3d.box("vent cutter", VENT_CUT_DEPTH + VENT_CUTTER_EXTRA_DEPTH, VENT_SLOT_WIDTH, VENT_SLOT_LENGTH)
vent = s3d.at(vent, z=(KNOB_HEIGHT - VENT_SLOT_LENGTH) / 2)
s3d.cut(body, s3d.at(vent, on=s3d.ring(VENT_SLOT_COUNT, KNOB_DIAMETER / 2 - VENT_CUT_DEPTH / 2)))