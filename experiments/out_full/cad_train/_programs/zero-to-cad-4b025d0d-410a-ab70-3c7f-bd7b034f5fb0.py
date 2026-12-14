import sand3d as s3d
import math

BASE_RADIUS = 15.0
TOP_RADIUS = 8.0
KNOB_HEIGHT = 30.0
SHAFT_RADIUS = 4.0
SHAFT_LENGTH = 10.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_OFFSET = 6.0
CHAMFER_SIZE = 0.8
GROOVE_WIDTH = BASE_RADIUS * 0.8
GROOVE_DEPTH = 2.0
GROOVE_OFFSET_Z = KNOB_HEIGHT - 5.0

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
knob = s3d.at(s3d.cone("knob", 2 * BASE_RADIUS, KNOB_HEIGHT, d2=2 * TOP_RADIUS), z=SHAFT_LENGTH)
s3d.join(knob, shaft)
s3d.hole(knob, SET_SCREW_DIAMETER, depth=2 * BASE_RADIUS, on=s3d.Frame((BASE_RADIUS, SET_SCREW_OFFSET, SHAFT_LENGTH + KNOB_HEIGHT / 2), (1, 0, 0), (0, 0, 1)))
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, GROOVE_DEPTH, GROOVE_DEPTH), z=SHAFT_LENGTH + GROOVE_OFFSET_Z - GROOVE_DEPTH / 2)
s3d.cut(knob, groove)
s3d.chamfer(knob, CHAMFER_SIZE, angle=math.degrees(0.35))