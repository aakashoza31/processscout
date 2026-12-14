import sand3d as s3d
import math

FLANGE_WIDTH = 8.9
SHAFT_RADIUS = 5.0
OUTER_RADIUS = 18.0
INNER_FILLET_RADIUS = 2.286
SET_SCREW_DIAMETER = 3.0
SET_SCREW_DEPTH = 5.0
STEP_HEIGHT = 2.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 2.0

flange_height = FLANGE_WIDTH - STEP_HEIGHT
flange = s3d.extrude("Flange", s3d.circle(OUTER_RADIUS * 2), flange_height, on=s3d.Frame((0, 0, STEP_HEIGHT)))
s3d.hole(flange, SHAFT_RADIUS * 2)
s3d.chamfer(flange, INNER_FILLET_RADIUS, angle=30)
s3d.hole(flange, SET_SCREW_DIAMETER, on=s3d.Frame((OUTER_RADIUS - SET_SCREW_DEPTH, 0, STEP_HEIGHT + flange_height / 2), (1, 0, 0)))
groove = s3d.box("Groove", GROOVE_DEPTH, GROOVE_WIDTH, flange_height + OUTER_RADIUS * 2)
s3d.cut(flange, s3d.at(groove, x=OUTER_RADIUS - GROOVE_DEPTH / 2, z=STEP_HEIGHT + flange_height / 2))