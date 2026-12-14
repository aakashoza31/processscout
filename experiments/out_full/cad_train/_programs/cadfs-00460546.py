import sand3d as s3d
OUTER_WIDTH = 300.0
OUTER_HEIGHT = 300.0
BORDER = 50.0
THICKNESS = 2.0
frame = s3d.extrude("rectangular_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.pocket(frame, s3d.rect(OUTER_WIDTH - 2 * BORDER, OUTER_HEIGHT - 2 * BORDER), depth=THICKNESS, on=frame.face("top"))