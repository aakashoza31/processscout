import sand3d as s3d

HALF_WIDTH = 6.35
HALF_HEIGHT = 12.7
OUTER_TIP = 13.716
HOLE_RADIUS = 6.35
DEPTH = 25.4

profile = s3d.poly([(-HALF_WIDTH, -HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (OUTER_TIP, 0), (HALF_WIDTH, HALF_HEIGHT), (-HALF_WIDTH, HALF_HEIGHT), (-OUTER_TIP, 0)])
part = s3d.extrude("ExtrudedHexagonalRing", profile, DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS)