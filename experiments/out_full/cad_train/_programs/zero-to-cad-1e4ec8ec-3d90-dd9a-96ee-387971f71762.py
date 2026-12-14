import sand3d as s3d

BODY_LENGTH = 80
BODY_WIDTH = 30
BODY_THICKNESS = 15
OPENING_WIDTH = 20
OPENING_HEIGHT = 12
OPENING_DEPTH = BODY_THICKNESS - 3
CHAMFER = 2

body = s3d.box("body", BODY_LENGTH, BODY_WIDTH, BODY_THICKNESS)
s3d.chamfer(body, CHAMFER, edges="top")
s3d.pocket(body, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=OPENING_DEPTH, on=body.face("top"))
s3d.chamfer(body, CHAMFER, edges="top")