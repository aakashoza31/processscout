import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 25.0
HEIGHT = 60.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 45.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 3.0
POCKET_HEIGHT = 30.0
POCKET_Z = 15.0
TOP_CHAMFER = 2.0

body = s3d.tube("XMountSocket", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, HEIGHT)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS + RIB_THICKNESS / 2))
s3d.join(body, ribs)
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, RIB_THICKNESS + RIB_THICKNESS, POCKET_HEIGHT), x=INNER_RADIUS - POCKET_DEPTH / 2, z=POCKET_Z)
s3d.cut(body, pocket)
s3d.chamfer(body, TOP_CHAMFER, edges="top")