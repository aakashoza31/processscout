import sand3d as s3d

BODY_DIAMETER = 50.0
BODY_HEIGHT = 20.0
KNURL_TOOTH_DEPTH = 2.0
KNURL_TOOTH_WIDTH = 3.0
KNURL_TOOTH_HEIGHT = 5.0
KNURL_COUNT = 24
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 8.0
TOP_CHAMFER = 0.8
EDGE_CHAMFER = 0.5
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 3.0

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_HEIGHT)
teeth = s3d.at(s3d.box("knurl tooth", KNURL_TOOTH_WIDTH, KNURL_TOOTH_HEIGHT, KNURL_TOOTH_DEPTH), on=s3d.ring(KNURL_COUNT, BODY_DIAMETER / 2 + KNURL_TOOTH_DEPTH / 2), z=0)
s3d.join(body, teeth)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=body.face("top"))
s3d.hole(body, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=body.face("top"))
s3d.chamfer(body, EDGE_CHAMFER, angle=30)
s3d.chamfer(body, TOP_CHAMFER, angle=30, edges="top")