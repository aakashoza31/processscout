import sand3d as s3d
import math
OUTER_TOP_RADIUS = 17.0
OUTER_BOTTOM_RADIUS = 22.0
RIM_HEIGHT = 4.0
BOTTOM_HEIGHT = -3.0
HOLE_DIAMETER = 3.2639
COUNTERSINK_DIAMETER = 6.477
COUNTERSINK_ANGLE = 82.0
HOLE_RADIUS = HOLE_DIAMETER / 2
COUNTERSINK_RADIUS = COUNTERSINK_DIAMETER / 2
COUNTERSINK_DEPTH = (COUNTERSINK_RADIUS - HOLE_RADIUS) / math.tan(math.radians(COUNTERSINK_ANGLE) / 2)
# Radial and axial control points defining the fitted outside wall; axial coordinates are raised by the part's base offset.
OUTSIDE_WALL = [(17.0, 7.0), (17.93, 6.73), (20.08, 5.08), (OUTER_BOTTOM_RADIUS, 0.0)]
SECTION = [
    (HOLE_RADIUS, 0),
    (HOLE_RADIUS, 3 - COUNTERSINK_DEPTH),
    (COUNTERSINK_RADIUS, 3),
    (OUTER_TOP_RADIUS, 3),
    (OUTER_TOP_RADIUS, 3 + RIM_HEIGHT),
    s3d.spline(OUTSIDE_WALL),
    (OUTER_BOTTOM_RADIUS, 0),
    (HOLE_RADIUS, 0),
]
part = s3d.revolve("ParametricRevolvedPart", s3d.poly(SECTION))