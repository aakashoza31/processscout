import sand3d as s3d
import math
OUTER_DIAMETER = 50.0
INNER_TOP_DIAMETER = 20.0
INNER_BOTTOM_DIAMETER = 30.0
LENGTH = 70.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.5
KNURL_SPACING = 3.0
CHAMFER_SIZE = 0.8
KNURL_COUNT = int(360 / (KNURL_WIDTH + KNURL_SPACING))
OUTER_RADIUS = OUTER_DIAMETER / 2
RIB_RADIUS = OUTER_RADIUS + KNURL_DEPTH / 2
TAPER_ANGLE = math.degrees(math.atan((INNER_BOTTOM_DIAMETER - INNER_TOP_DIAMETER) / (2 * LENGTH)))
body = s3d.extrude("body", s3d.circle(OUTER_DIAMETER), LENGTH)
bore = s3d.extrude("bore_tool", s3d.circle(INNER_BOTTOM_DIAMETER), LENGTH, taper=TAPER_ANGLE)
body = s3d.cut(body, bore)
ribs = s3d.at(s3d.box("rib", KNURL_WIDTH, KNURL_DEPTH, LENGTH), on=s3d.ring(KNURL_COUNT, RIB_RADIUS))
body = s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")