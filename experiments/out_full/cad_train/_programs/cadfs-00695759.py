import sand3d as s3d

HALF_WIDTH = 6.5
BODY_WIDTH = 2 * HALF_WIDTH
BODY_DEPTH = 6.0
RECESS_HALF_WIDTH = 5.0
RECESS_DEPTH = 4.5
NOTCH_HALF_WIDTH = 5.0
NOTCH_HEIGHT = 1.0
EDGE_CHAMFER = 0.5

body = s3d.box("Body", BODY_WIDTH, BODY_WIDTH, BODY_DEPTH)
s3d.pocket(body, s3d.rect(2 * RECESS_HALF_WIDTH, 2 * RECESS_HALF_WIDTH), depth=RECESS_DEPTH, on=body.face("bottom"))
notch_x = s3d.extrude("Side notch X tool", s3d.rect(BODY_WIDTH + 2, 2 * NOTCH_HALF_WIDTH), 2 * NOTCH_HEIGHT)
notch_y = s3d.extrude("Side notch Y tool", s3d.rect(2 * NOTCH_HALF_WIDTH, BODY_WIDTH + 2), 2 * NOTCH_HEIGHT)
s3d.cut(body, s3d.at(s3d.copy(notch_x), x=-(HALF_WIDTH + 1)), s3d.at(s3d.copy(notch_x), x=HALF_WIDTH + 1), s3d.at(s3d.copy(notch_y), y=-(HALF_WIDTH + 1)), s3d.at(s3d.copy(notch_y), y=HALF_WIDTH + 1))
s3d.delete(notch_x)
s3d.delete(notch_y)
s3d.chamfer(body, EDGE_CHAMFER, edges="all", angle=30)