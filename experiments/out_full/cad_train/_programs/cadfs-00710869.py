import sand3d as s3d

LARGE_CENTER = (-105.96, 0.0)
SMALL_CENTER = (51.55, -8.02)
LARGE_OUTER_RADIUS = 73.17
LARGE_HOLE_RADIUS = 38.68
SMALL_OUTER_RADIUS = 41.53
SMALL_HOLE_RADIUS = 20.64
PLATE_DEPTH = 12.7
EXTRUDE_OFFSET = 25.4
CHAMFER_WIDTH = 5.08

# The following are the four measured corner coordinates of the bridge sketch, in mm.
BRIDGE_POINTS = [(-85.93, 70.38), (45.30, 33.04), (57.80, -49.07), (-94.94, -72.34)]
X_SHIFT = -(LARGE_CENTER[0] - LARGE_OUTER_RADIUS + SMALL_CENTER[0] + SMALL_OUTER_RADIUS) / 2
profile = s3d.poly([(x + X_SHIFT, y) for x, y in BRIDGE_POINTS])
body = s3d.extrude("link", profile, PLATE_DEPTH)
large_end = s3d.at(s3d.extrude("large end", s3d.circle(2 * LARGE_OUTER_RADIUS), PLATE_DEPTH), x=LARGE_CENTER[0] + X_SHIFT, y=LARGE_CENTER[1])
small_end = s3d.at(s3d.extrude("small end", s3d.circle(2 * SMALL_OUTER_RADIUS), PLATE_DEPTH), x=SMALL_CENTER[0] + X_SHIFT, y=SMALL_CENTER[1])
s3d.join(body, large_end, small_end)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=(LARGE_CENTER[0] + X_SHIFT, LARGE_CENTER[1]))
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=(SMALL_CENTER[0] + X_SHIFT, SMALL_CENTER[1]))
s3d.chamfer(body, CHAMFER_WIDTH, edges="top")