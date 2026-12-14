import sand3d as s3d

OUTER_WIDTH = 1000.0
OUTER_HEIGHT = 1710.0
BASE_DEPTH = 40.0
RAISED_DEPTH = 2.0
OUTER_INSET = 2.0
FRAME_WIDTH = 30.0

INNER_WIDTH = OUTER_WIDTH - 2 * FRAME_WIDTH
INNER_HEIGHT = OUTER_HEIGHT - 2 * FRAME_WIDTH
RAISED_WIDTH = OUTER_WIDTH - 2 * OUTER_INSET
RAISED_HEIGHT = OUTER_HEIGHT - 2 * OUTER_INSET

base = s3d.extrude("base_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), BASE_DEPTH)
base_opening = s3d.extrude("base_opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), BASE_DEPTH)
s3d.cut(base, base_opening)
raised = s3d.extrude("raised_frame", s3d.rect(RAISED_WIDTH, RAISED_HEIGHT), RAISED_DEPTH)
raised_opening = s3d.extrude("raised_opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), RAISED_DEPTH)
s3d.cut(raised, raised_opening)
s3d.at(raised, z=BASE_DEPTH)
