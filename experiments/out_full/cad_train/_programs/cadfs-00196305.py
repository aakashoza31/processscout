import sand3d as s3d
import math
OUTER_APOTHEM = 63.09
INNER_APOTHEM = 47.25
BODY_DEPTH = 111.76
CUT_DEPTH = 198.374
SIDE_COUNT = 6
OUTER_RADIUS = 2.0 * OUTER_APOTHEM / math.sqrt(3.0)
INNER_RADIUS = 2.0 * INNER_APOTHEM / math.sqrt(3.0)

body = s3d.extrude("OuterBody", s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS), BODY_DEPTH, on=s3d.Frame().turn(rz=math.degrees(math.atan2(62.08, 38.11))))
cutter = s3d.extrude("HexagonalCut", s3d.polygon(SIDE_COUNT, 2 * INNER_RADIUS), CUT_DEPTH)
cutter = s3d.at(cutter, z=BODY_DEPTH - CUT_DEPTH, rz=30)
s3d.cut(body, cutter)