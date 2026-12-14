import sand3d as s3d
import math

OUTER_RADIUS = 45
INNER_RADIUS = 20
FLANGE_THICKNESS = 10
INNER_FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5
HOLE_COUNT = 4
HOLE_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2
BEARING_OUTER_RADIUS = 18
BEARING_SEAT_LENGTH = 4
DOVETAIL_DEPTH = 3
DOVETAIL_WIDTH = 4
DOVETAIL_START_Z = (FLANGE_THICKNESS - DOVETAIL_WIDTH) / 2
DOVETAIL_END_Z = (FLANGE_THICKNESS + DOVETAIL_WIDTH) / 2

base = s3d.extrude("base", s3d.circle(2 * OUTER_RADIUS), FLANGE_THICKNESS)
s3d.hole(base, 2 * INNER_RADIUS)
s3d.fillet(base, INNER_FILLET_RADIUS, edges="top bottom cut")
groove_outer = s3d.cylinder("dovetail_outer", 2 * (INNER_RADIUS + DOVETAIL_DEPTH), DOVETAIL_WIDTH)
groove_inner = s3d.cylinder("dovetail_inner", 2 * INNER_RADIUS, DOVETAIL_WIDTH + 2 * CHAMFER_DISTANCE)
groove_inner = s3d.at(groove_inner, z=-CHAMFER_DISTANCE)
s3d.cut(groove_outer, groove_inner)
groove_outer = s3d.at(groove_outer, z=DOVETAIL_START_Z)
s3d.cut(base, groove_outer)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=20)
