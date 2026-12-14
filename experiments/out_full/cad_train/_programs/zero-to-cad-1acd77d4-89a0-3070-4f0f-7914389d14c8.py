import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
THICKNESS = 8.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
COUNTERSINK_ANGLE = 82.0
HOLE_RADIUS = 30.0
RECESS_RADIUS = 10.0
RECESS_DEPTH = 2.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
groove = s3d.at(s3d.tube("Groove cutter", OUTER_DIAMETER, OUTER_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH), z=THICKNESS - GROOVE_DEPTH)
s3d.cut(part, groove)
s3d.hole(part, HOLE_DIAMETER, csk=(HOLE_DIAMETER + 2 * (HOLE_DIAMETER / 2), COUNTERSINK_ANGLE), on=s3d.ring(4, HOLE_RADIUS))
s3d.pocket(part, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=part.face("top"))