import sand3d as s3d
import math

OUTER_RADIUS = 11.0
MAIN_BORE_RADIUS = 3.8
LOWER_BORE_RADIUS = 3.3
BASE_THICKNESS = 2.5
LOWER_RING_DEPTH = 1.0
BOLT_CIRCLE_RADIUS = 7.0
BOLT_HOLE_RADIUS = 0.8 / 2.0
COUNTERSINK_RADIUS = 1.6 / 2.0
COUNTERSINK_ANGLE = 135.0
COUNTERSINK_DEPTH = (COUNTERSINK_RADIUS - BOLT_HOLE_RADIUS) / math.tan(math.radians(COUNTERSINK_ANGLE) / 2.0)
HOLE_COUNT = 4

body = s3d.extrude("Body", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
body = s3d.at(body, z=LOWER_RING_DEPTH)
s3d.hole(body, MAIN_BORE_RADIUS * 2)
lower_ring = s3d.extrude("Lower ring", s3d.circle(MAIN_BORE_RADIUS * 2), LOWER_RING_DEPTH)
s3d.hole(lower_ring, LOWER_BORE_RADIUS * 2)
s3d.join(body, lower_ring)
bolt_frames = s3d.ring(HOLE_COUNT, BOLT_CIRCLE_RADIUS, start=0).move(z=BASE_THICKNESS + LOWER_RING_DEPTH)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=bolt_frames, depth=BASE_THICKNESS + LOWER_RING_DEPTH)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=bolt_frames, csk=(COUNTERSINK_RADIUS * 2, COUNTERSINK_ANGLE))