import sand3d as s3d
OUTER_WIDTH = 15.8
OUTER_HEIGHT = 12.7
DEPTH = 7.8
RIGHT_MARGIN = 2.51
LEFT_MARGIN = 15.8 - 13.41
BOTTOM_MARGIN = 2.33
TOP_MARGIN = 12.7 - 9.92
frame = s3d.extrude("ParametricFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
opening = s3d.extrude("opening", s3d.rect(OUTER_WIDTH - LEFT_MARGIN - RIGHT_MARGIN, OUTER_HEIGHT - BOTTOM_MARGIN - TOP_MARGIN), DEPTH)
opening = s3d.at(opening, x=(LEFT_MARGIN - RIGHT_MARGIN) / 2, y=(BOTTOM_MARGIN - TOP_MARGIN) / 2)
s3d.cut(frame, opening)