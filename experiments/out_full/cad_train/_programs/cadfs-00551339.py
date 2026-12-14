import sand3d as s3d

OUTER_WIDTH = 304.8
OUTER_HEIGHT = 203.2
SLOT_WIDTH = 254.0
SLOT_HEIGHT = 50.8
THICKNESS = 25.4

frame = s3d.extrude("rectangular_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.pocket(frame, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS, on=frame.face("top").move(y=52.4))