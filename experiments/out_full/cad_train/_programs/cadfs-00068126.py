import sand3d as s3d
import math
FLAT_RADIUS = 31.75
OUTER_RADIUS = FLAT_RADIUS / math.cos(math.radians(30))
BORE_RADIUS = 19.05
THICKNESS = 25.4
EDGE_RADIUS = 5.08
SIDE_COUNT = 6
body = s3d.extrude("HexagonalPart", s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS), THICKNESS)
s3d.soften(body, EDGE_RADIUS, angle=80)
s3d.hole(body, 2 * BORE_RADIUS, depth=THICKNESS, on=body.face("top"))