import sand3d as s3d
OUTER_WIDTH = 10
OUTER_HEIGHT = OUTER_WIDTH
INNER_WIDTH = 6
INNER_HEIGHT = INNER_WIDTH
FRAME_WIDTH = (OUTER_WIDTH - INNER_WIDTH) / 2
DEPTH = 7
OFFSET = 25
frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH, on=frame.face("top"))
s3d.at(frame, x=-OUTER_WIDTH / 2, y=OUTER_HEIGHT / 2)