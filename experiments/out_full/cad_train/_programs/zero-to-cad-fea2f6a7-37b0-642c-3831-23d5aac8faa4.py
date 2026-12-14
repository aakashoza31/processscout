import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
THICKNESS = 10.0
CHAMFER = 1.0
TAP_HOLE_DIAMETER = 5.0
LOCK_POCKET_WIDTH = 8.0
LOCK_POCKET_DEPTH = 4.0
LOCK_POCKET_HEIGHT = 3.0
LOCK_POCKET_OFFSET = 20.0

body = s3d.extrude("Body", s3d.polygon(6, OUTER_RADIUS), THICKNESS)
inner = s3d.extrude("InnerHexCutter", s3d.polygon(6, INNER_RADIUS), THICKNESS)
s3d.cut(body, inner)
s3d.chamfer(body, CHAMFER, edges="all", angle=45)