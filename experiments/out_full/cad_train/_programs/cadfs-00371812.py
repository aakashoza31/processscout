import sand3d as s3d

OUTER_WIDTH = 90.38
OUTER_DEPTH = 47.24
INNER_WIDTH = 57.47
INNER_DEPTH = 18.96
HEIGHT = 88.9

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), HEIGHT)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=HEIGHT, on=frame.face("top"))
s3d.at(frame, x=-21.98, y=6.23)