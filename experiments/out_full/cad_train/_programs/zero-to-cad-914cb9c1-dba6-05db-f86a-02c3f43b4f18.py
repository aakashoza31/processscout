import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 15.0
FLAT_SPOT_WIDTH = 12.0
FLAT_SPOT_DEPTH = 3.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = 10.0
SET_SCREW_RADIUS = 2.0
SET_SCREW_DEPTH = 8.0
SET_SCREW_OFFSET = 12.0
CHAMFER_DISTANCE = 0.5

knob = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
flat_cutter = s3d.at(s3d.box("Flat spot cutter", FLAT_SPOT_WIDTH, KNOB_HEIGHT, FLAT_SPOT_DEPTH), x=KNOB_OUTER_RADIUS)
s3d.cut(knob, flat_cutter)
s3d.hole(knob, SET_SCREW_RADIUS * 2, on=(SET_SCREW_OFFSET, 0), depth=SET_SCREW_DEPTH)
s3d.chamfer(knob, CHAMFER_DISTANCE, edges="cut", angle=45)
