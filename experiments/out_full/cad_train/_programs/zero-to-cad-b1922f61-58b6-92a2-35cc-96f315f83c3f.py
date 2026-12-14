import sand3d as s3d
import math

OUTER_DIA = 80.0
SEGMENT_THICKNESS = 12.0
ARC_WIDTH = 50.0
RADIAL_DEPTH = 15.0
CHAMFER = 0.8
HOLE_DIA = 4.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0

OUTER_RADIUS = OUTER_DIA / 2
INNER_RADIUS = OUTER_RADIUS - RADIAL_DEPTH
CENTRAL_ANGLE = math.degrees(2 * math.asin(ARC_WIDTH / (2 * INNER_RADIUS)))
X_SHIFT = (OUTER_RADIUS + INNER_RADIUS) / 2
segment = s3d.extrude("Segment", s3d.poly([
    s3d.arc(center=(-X_SHIFT, 0), r=OUTER_RADIUS, start=-CENTRAL_ANGLE / 2, end=CENTRAL_ANGLE / 2),
    (INNER_RADIUS * math.cos(CENTRAL_ANGLE / 2) - X_SHIFT, INNER_RADIUS * math.sin(CENTRAL_ANGLE / 2)),
    s3d.arc(center=(-X_SHIFT, 0), r=INNER_RADIUS, start=CENTRAL_ANGLE / 2, end=360 - CENTRAL_ANGLE / 2),
    (OUTER_RADIUS * math.cos(-CENTRAL_ANGLE / 2) - X_SHIFT, OUTER_RADIUS * math.sin(-CENTRAL_ANGLE / 2)),
]), SEGMENT_THICKNESS + 2 * CHAMFER)
s3d.chamfer(segment, CHAMFER, edges="side")