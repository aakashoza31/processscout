import sand3d as s3d
import math

OUTER_RADIUS = 40
INNER_RADIUS = 15
FLANGE_THICKNESS = 10
MAGNET_CYL_DIAMETER = 12
MAGNET_CYL_DEPTH = 4
LATCH_SLOT_WIDTH = 20
LATCH_SLOT_HEIGHT = 6
LATCH_FILLET_RADIUS = 2
EDGE_CHAMFER = 1
BOLT_HOLE_DIAMETER = 5
BOLT_CIRCLE_RADIUS = 30
BOLT_COUNT = 4

flange = s3d.extrude("Flange", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS)
s3d.hole(flange, 2 * INNER_RADIUS)
s3d.hole(flange, MAGNET_CYL_DIAMETER, on=s3d.Frame((OUTER_RADIUS - MAGNET_CYL_DEPTH, 0, 0)))
latch_cutter = s3d.at(s3d.extrude("Latch pocket cutter", s3d.rect(LATCH_SLOT_WIDTH, LATCH_SLOT_HEIGHT), FLANGE_THICKNESS / 2), x=OUTER_RADIUS - LATCH_SLOT_WIDTH / 2)
s3d.cut(flange, latch_cutter)
s3d.hole(flange, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))
s3d.chamfer(flange, EDGE_CHAMFER, edges="top")