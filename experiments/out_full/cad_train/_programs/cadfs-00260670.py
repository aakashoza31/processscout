import sand3d as s3d
OUTER_WIDTH = 381.0
OUTER_HEIGHT = 381.0
INNER_WIDTH = 317.5
INNER_HEIGHT = 317.5
DEPTH = 25.4
frame = s3d.extrude("rectangular_frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH)