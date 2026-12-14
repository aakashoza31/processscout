import sand3d as s3d

BODY_WIDTH = 177.8
BODY_HEIGHT = 76.2
BODY_DEPTH = 177.8
RECESS_WIDTH = 50.8
RECESS_HEIGHT = 25.4
RECESS_DEPTH = 20.32
STUD_WIDTH = 2.59
STUD_LENGTH = 7.6
STUD_HEIGHT = 3 / 101.6

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
top = body.face("top")
left = top.move(x=-BODY_WIDTH / 2 + RECESS_WIDTH / 2, y=-BODY_HEIGHT / 2 + RECESS_HEIGHT / 2)
right = top.move(x=BODY_WIDTH / 2 - RECESS_WIDTH / 2, y=-BODY_HEIGHT / 2 + RECESS_HEIGHT / 2)
s3d.pocket(body, s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), depth=RECESS_DEPTH, on=[left, right])
floors = [left.offset(-RECESS_DEPTH), right.offset(-RECESS_DEPTH)]
pads = s3d.at(s3d.box("Raised feature", STUD_WIDTH, STUD_LENGTH, STUD_HEIGHT), on=floors)
s3d.join(body, pads)
