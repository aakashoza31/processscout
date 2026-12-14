import sand3d as s3d

BASE_WIDTH = 114.3
BASE_DEPTH = 152.4
BASE_HEIGHT = 101.6
BASE_CENTER_X = -6.72
BASE_CENTER_Y = 26.52
FIRST_WIDTH = 50.8
FIRST_DEPTH = 50.8
FIRST_CUT_DEPTH = 38.1
SECOND_CUT_DEPTH = 63.5

base = s3d.extrude("MainSolid", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.pocket(base, s3d.rect(FIRST_WIDTH, FIRST_DEPTH), depth=FIRST_CUT_DEPTH,
           on=s3d.Frame((0.541, 40.11, BASE_HEIGHT)))
# The following rounded-to-0.01 mm points are the shifted source pocket outline.
SECOND_POCKET_OUTLINE = [
    (-24.86, 14.71),
    (-30.21, 14.71),
    (-30.21, -49.57),
    (33.05, -49.57),
    (33.05, 14.71),
    (25.94, 14.71),
]
s3d.pocket(base, s3d.poly(SECOND_POCKET_OUTLINE), depth=SECOND_CUT_DEPTH,
           on=s3d.Frame((0, 0, BASE_HEIGHT)))