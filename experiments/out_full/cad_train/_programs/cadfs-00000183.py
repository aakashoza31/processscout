import sand3d as s3d
import math

LARGE_RADIUS = 76.2
SMALL_RADIUS = 25.4
SMALL_CENTER_X = 209.45
DEPTH = 76.2
LARGE_HOLE_RADIUS = 38.98
SMALL_HOLE_RADIUS = 19.78
HOLE_DEPTH = 50.8
EDGE_RADIUS = 5.08
CENTER_SHIFT = 155.55
LARGE_TANGENT_ANGLE = math.degrees(math.atan2(73.92, 18.48))
SMALL_TANGENT_ANGLE = math.degrees(math.atan2(24.64, 215.61 - SMALL_CENTER_X))

# Tangent points and arc runs define the two-ended link outline.
OUTLINE = [
    (-137.07, 73.92),
    (60.06, 24.64),
    s3d.arc(center=(SMALL_CENTER_X - CENTER_SHIFT, 0), r=SMALL_RADIUS, start=SMALL_TANGENT_ANGLE, end=-SMALL_TANGENT_ANGLE),
    (-137.07, -73.92),
    s3d.arc(center=(-CENTER_SHIFT, 0), r=LARGE_RADIUS, start=-LARGE_TANGENT_ANGLE, end=-(360-LARGE_TANGENT_ANGLE)),
]
body = s3d.extrude("Body", s3d.poly(OUTLINE), DEPTH)
s3d.hole(body, LARGE_HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(-CENTER_SHIFT, 0))
s3d.hole(body, SMALL_HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(SMALL_CENTER_X-CENTER_SHIFT, 0))
s3d.fillet(body, EDGE_RADIUS, edges="top")