import sand3d as s3d

OUTER_WIDTH = 50.8
OUTER_HEIGHT = 50.8
LENGTH = 146.05
INNER_X_LEFT = -47.36
INNER_X_RIGHT = -1.91
INNER_Y_BOTTOM = 1.72
INNER_Y_TOP = 46.97

outer = s3d.extrude("RectangularTube", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH)
inner = s3d.at(s3d.extrude("inner cut", s3d.rect(INNER_X_RIGHT - INNER_X_LEFT, INNER_Y_TOP - INNER_Y_BOTTOM), LENGTH), x=(INNER_X_LEFT + INNER_X_RIGHT) / 2 + OUTER_WIDTH / 2, y=(INNER_Y_BOTTOM + INNER_Y_TOP) / 2 - OUTER_HEIGHT / 2)
s3d.cut(outer, inner)