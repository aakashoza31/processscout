import sand3d as s3d
import math
OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
LENGTH = 40.0
DOVETAIL_WIDTH = 12.0
DOVETAIL_DEPTH = 6.0
DOVETAIL_ANGLE = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
THREAD_DIAMETER = 6.0
THREAD_LENGTH = 10.0
INSERT_SPACING = 20.0
INSERT_MARGIN = 10.0

body = s3d.tube("Result", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)
slope = math.tan(math.radians(DOVETAIL_ANGLE)) * DOVETAIL_DEPTH
top_width = DOVETAIL_WIDTH - 2 * slope
profile = s3d.poly([(-DOVETAIL_WIDTH / 2, 0), (DOVETAIL_WIDTH / 2, 0), (top_width / 2, DOVETAIL_DEPTH), (-top_width / 2, DOVETAIL_DEPTH)])
groove = s3d.extrude("Dovetail groove", profile, OUTER_RADIUS - INNER_RADIUS + 1.0, on=s3d.Frame((OUTER_RADIUS - (OUTER_RADIUS - INNER_RADIUS) / 2, 0, LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER_DIST, angle=20.0)