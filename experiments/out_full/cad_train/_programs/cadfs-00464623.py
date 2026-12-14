import sand3d as s3d

OUTER_WIDTH = 93.98
OUTER_HEIGHT = 127.0
OPENING_WIDTH = 50.377
OPENING_HEIGHT = 54.727
THICKNESS = 1.6002

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.pocket(frame, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=THICKNESS, on=frame.face("top").move(z=0))
