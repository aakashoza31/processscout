import sand3d as s3d
import math

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 12.0
SHOULDER_RADIUS = 15.0
SHOULDER_HEIGHT = 3.0
SHAFT_RADIUS = 7.0
SHAFT_HEIGHT = 8.0
SET_SCREW_RADIUS = 1.5
SET_SCREW_OFFSET = 10.0
GRIP_SLOT_WIDTH = 3.0
GRIP_SLOT_DEPTH = 5.0
GRIP_SLOT_COUNT = 6
CHAMFER_DIST = 0.8

knob = s3d.revolve("Knob", [(0, 0), (0, KNOB_HEIGHT - SHOULDER_HEIGHT), (SHOULDER_RADIUS, KNOB_HEIGHT - SHOULDER_HEIGHT), (OUTER_RADIUS, KNOB_HEIGHT), (OUTER_RADIUS, 0)])
shaft_start_x = KNOB_HEIGHT - SHAFT_HEIGHT
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), x=shaft_start_x, y=0, z=0, ry=90)
s3d.join(knob, shaft)
s3d.hole(knob, SET_SCREW_RADIUS * 2, on=[s3d.Frame((SET_SCREW_OFFSET, 0, 0))])
slot = s3d.box("Grip_Slot", GRIP_SLOT_WIDTH, GRIP_SLOT_DEPTH, KNOB_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(GRIP_SLOT_COUNT, OUTER_RADIUS - GRIP_SLOT_DEPTH / 2))
s3d.cut(knob, slots)
s3d.chamfer(knob, CHAMFER_DIST, angle=45)