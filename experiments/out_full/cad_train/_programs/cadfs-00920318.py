import sand3d as s3d

LEFT_TOP_X = -231.13
RIGHT_TOP_X = 298.87
SHEET_LENGTH = 260
FLANGE_BOTTOM_Y = -45
INNER_TOP_Y = 15
OUTER_TOP_Y = 19
LEFT_INNER_X = LEFT_TOP_X - 15
LEFT_OUTER_X = LEFT_TOP_X - 19
RIGHT_INNER_X = RIGHT_TOP_X + 15
RIGHT_OUTER_X = RIGHT_TOP_X + 19
NOTCH_HALF_WIDTH = 70
NOTCH_CORNER_RADIUS = 5
NOTCH_TOP_Y = -35
NOTCH_BOTTOM_Y = -45
CUT_LENGTH = 600

profile = s3d.poly([
    (LEFT_INNER_X, FLANGE_BOTTOM_Y),
    (LEFT_INNER_X, 0),
    s3d.arc(center=(LEFT_TOP_X, 0), r=15, start=180, end=90),
    (RIGHT_TOP_X, INNER_TOP_Y),
    s3d.arc(center=(RIGHT_TOP_X, 0), r=15, start=90, end=0),
    (RIGHT_INNER_X, FLANGE_BOTTOM_Y),
    (RIGHT_OUTER_X, FLANGE_BOTTOM_Y),
    (RIGHT_OUTER_X, 0),
    s3d.arc(center=(RIGHT_TOP_X, 0), r=19, start=0, end=90),
    (LEFT_TOP_X, OUTER_TOP_Y),
    s3d.arc(center=(LEFT_TOP_X, 0), r=19, start=90, end=180),
    (LEFT_OUTER_X, FLANGE_BOTTOM_Y),
])
body = s3d.extrude("FoldedSheet", profile, SHEET_LENGTH)
notch = s3d.extrude("notch", s3d.rect(NOTCH_HALF_WIDTH * 2, NOTCH_TOP_Y - NOTCH_BOTTOM_Y, r=NOTCH_CORNER_RADIUS), CUT_LENGTH, both=True)
notch = s3d.at(notch, x=(LEFT_OUTER_X + RIGHT_OUTER_X) / 2, y=(NOTCH_TOP_Y + NOTCH_BOTTOM_Y) / 2, z=SHEET_LENGTH / 2, rx=90)
s3d.cut(body, notch)
body = s3d.at(body, x=-(LEFT_OUTER_X + RIGHT_OUTER_X) / 2, y=0, z=0)
