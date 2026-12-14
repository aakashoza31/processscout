import sand3d as s3d

OUTER_WIDTH = 127.0
OUTER_HEIGHT = 127.0
INNER_WIDTH = 101.6
INNER_HEIGHT = 101.6
DEPTH = 25.4
INNER_EDGE_RADIUS = 5.08
BEVEL_SEGMENTS = 8

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH, on=frame.face("top"))
s3d.fillet(frame, INNER_EDGE_RADIUS, edges="top")