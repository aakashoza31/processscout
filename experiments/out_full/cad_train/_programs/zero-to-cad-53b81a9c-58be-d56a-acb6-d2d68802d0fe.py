import sand3d as s3d
import math

NUT_HEIGHT = 12.0
OUTER_RADIUS = 20.0
INNER_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 10.0
CHAMFER_DISTANCE = 0.5

profile = s3d.spline([
    (OUTER_RADIUS, 0), (OUTER_RADIUS * 0.9, 5), (OUTER_RADIUS * 0.8, 10),
    (OUTER_RADIUS * 0.9, 15), (OUTER_RADIUS, 20), (OUTER_RADIUS * 0.5, 22),
    (0, OUTER_RADIUS), (-OUTER_RADIUS * 0.5, 22), (-OUTER_RADIUS, 20),
    (-OUTER_RADIUS * 0.9, 15), (-OUTER_RADIUS * 0.8, 10), (-OUTER_RADIUS * 0.9, 5),
    (-OUTER_RADIUS, 0), (-OUTER_RADIUS * 0.9, -5), (-OUTER_RADIUS * 0.8, -10),
    (-OUTER_RADIUS * 0.9, -15), (-OUTER_RADIUS, -20), (-OUTER_RADIUS * 0.5, -22),
    (0, -OUTER_RADIUS), (OUTER_RADIUS * 0.5, -22), (OUTER_RADIUS, -20),
    (OUTER_RADIUS * 0.9, -15), (OUTER_RADIUS * 0.8, -10), (OUTER_RADIUS * 0.9, -5),
], closed=True)
body = s3d.extrude("Profile", profile, NUT_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
s3d.hole(body, INNER_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=body.face("top"))