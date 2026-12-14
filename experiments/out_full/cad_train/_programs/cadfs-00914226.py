import sand3d as s3d

OUTER_WIDTH = 300.0
OUTER_HEIGHT = 200.0
BODY_DEPTH = 50.0
RECESS_DEPTH = 1.8
RECESS_WIDTH = 197.0
RECESS_HEIGHT = 148.0
RECESS_X = 30.84
RECESS_Y = -2.76

body = s3d.box("Recessed rectangular solid", OUTER_WIDTH, OUTER_HEIGHT, BODY_DEPTH)
s3d.pocket(body, s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), depth=RECESS_DEPTH, on=body.face("top").move(x=RECESS_X, y=RECESS_Y))