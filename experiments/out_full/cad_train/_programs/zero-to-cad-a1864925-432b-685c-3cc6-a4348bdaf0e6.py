import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
HEIGHT = 40.0
WALL = 5.0
MARKER_DEPTH = 2.0
KNURL_WIDTH = 1.5
KNURL_HEIGHT = 4.0
KNURL_THICKNESS = 1.0
KNURL_PITCH = 4.0
CHAMFER = 0.5
body = s3d.tube("Result", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL, HEIGHT)
groove = s3d.at(s3d.cylinder("marker tool", OUTER_DIAMETER - 2 * WALL + 4.0, MARKER_DEPTH), z=HEIGHT - MARKER_DEPTH - 3.0)
s3d.cut(body, groove)
s3d.chamfer(body, CHAMFER, edges="top bottom", angle=30.0)
knurl_count = max(6, int((2 * math.pi * (OUTER_DIAMETER / 2)) / KNURL_PITCH))
knurls = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_HEIGHT, KNURL_THICKNESS), on=s3d.ring(knurl_count, OUTER_DIAMETER / 2 - KNURL_WIDTH / 2), z=HEIGHT / 2)
s3d.join(body, knurls)