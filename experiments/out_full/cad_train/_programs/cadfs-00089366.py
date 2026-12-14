import sand3d as s3d

OUTER_WIDTH = 12.0
OUTER_HEIGHT = 27.0
BASE_DEPTH = 1.2
OPENING_WIDTH = 5.0
OPENING_HEIGHT = 20.0
RAISED_WIDTH = 6.6
RAISED_HEIGHT = 21.6
RAISED_DEPTH = 4.2
CAP_DEPTH = 0.8

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), BASE_DEPTH)
base_opening = s3d.extrude("base opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), BASE_DEPTH)
s3d.cut(base, base_opening)
raised = s3d.extrude("raised", s3d.rect(RAISED_WIDTH, RAISED_HEIGHT), RAISED_DEPTH)
raised_opening = s3d.extrude("raised opening", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), RAISED_DEPTH)
s3d.cut(raised, raised_opening)
raised = s3d.at(raised, z=BASE_DEPTH)
s3d.join(base, raised)
cap = s3d.extrude("cap", s3d.rect(RAISED_WIDTH, RAISED_HEIGHT), CAP_DEPTH)
s3d.at(cap, z=BASE_DEPTH + RAISED_DEPTH)
