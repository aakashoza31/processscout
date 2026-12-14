import sand3d as s3d

OUTER_WIDTH = 140
OUTER_HEIGHT = 100
INNER_WIDTH = 120
INNER_HEIGHT = 80
CORNER_RADIUS = 5
DEPTH = 5

frame = s3d.extrude("RoundedFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH)