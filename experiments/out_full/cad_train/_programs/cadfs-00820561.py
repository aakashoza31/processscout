import sand3d as s3d

HALF_WIDTH = 9.96
HALF_HEIGHT = 5.75
CORNER_RADIUS = 3.0
THICKNESS = 6.0
EDGE_CHAMFER = 1.0
POCKET_RADIUS = 5.9
POCKET_DEPTH = 5.2
SEGMENTS_PER_CORNER = 12

body = s3d.extrude("Housing", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(body, EDGE_CHAMFER, edges="top bottom")
s3d.pocket(body, s3d.polygon(6, 2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=body.face("top"))