import sand3d as s3d

OUTER_WIDTH = 406.4
OUTER_HEIGHT = 711.2
INNER_WIDTH = 304.8
INNER_HEIGHT = 609.6
DEPTH = 50.8
CHAMFER_WIDTH = 12.7

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.chamfer(frame, CHAMFER_WIDTH, edges="top")
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH)