import sand3d as s3d

OUTER_WIDTH = 15.0
OUTER_LENGTH = 40.0
INNER_WIDTH = 7.75
INNER_LENGTH = 30.34
THICKNESS = 2.0

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), THICKNESS)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_LENGTH), depth=THICKNESS, on=frame.face("top"))