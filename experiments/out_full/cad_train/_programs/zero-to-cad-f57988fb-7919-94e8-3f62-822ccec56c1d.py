import sand3d as s3d
import math

TOTAL_HEIGHT = 50.0
OUTER_RADIUS = 20.0
INNER_RADIUS = 12.0
CAP_THICKNESS = 4.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 6.0
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5
CENTRAL_HOLE_DIAMETER = 6.0
SIDE_HOLE_DIAMETER = 3.0
SIDE_HOLE_COUNT = 4

body_height = TOTAL_HEIGHT - CAP_THICKNESS - GROOVE_DEPTH
body = s3d.cylinder("Part", 2 * OUTER_RADIUS, body_height)
cap = s3d.at(s3d.cylinder("Cap", 2 * INNER_RADIUS, TOTAL_HEIGHT - body_height), z=body_height)
s3d.join(body, cap)
s3d.fillet(body, FILLET_RADIUS, edges="Cap.bottom")
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.hole(body, SIDE_HOLE_DIAMETER, on=s3d.ring(SIDE_HOLE_COUNT, (OUTER_RADIUS + INNER_RADIUS) / 2))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)