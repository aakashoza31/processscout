import sand3d as s3d
import math

KNOB_HEIGHT = 20.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
SLOT_WIDTH = 2.0
SLOT_DEPTH = WALL_THICKNESS - 1.0
SLOTS_COUNT = 12
SET_SCREW_DIAMETER = 3.0
COUNTERBORE_DIAMETER = 5.5
COUNTERBORE_DEPTH = 4.0
FILLET_SMALL = 0.3
FILLET_RADIUS = 2.0

body = s3d.tube("knob", OUTER_RADIUS * 2, INNER_RADIUS * 2, KNOB_HEIGHT)
s3d.chamfer(body, FILLET_RADIUS, edges="top", angle=45.0)
slot = s3d.extrude("slot", s3d.rect(SLOT_DEPTH, KNOB_HEIGHT + 2.0), SLOT_WIDTH, both=True)
s3d.cut(body, s3d.at(slot, on=s3d.ring(SLOTS_COUNT, OUTER_RADIUS - SLOT_DEPTH / 2)))
s3d.fillet(body, FILLET_SMALL, edges="all")
screw_frame = s3d.Frame((OUTER_RADIUS - WALL_THICKNESS / 2, 0, KNOB_HEIGHT), normal=(1, 0, 0))
s3d.hole(body, SET_SCREW_DIAMETER, on=screw_frame, depth=WALL_THICKNESS + 2.0, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))