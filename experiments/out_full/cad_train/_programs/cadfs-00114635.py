import sand3d as s3d

BASE_WIDTH = 605
BASE_DEPTH = 880
BASE_HEIGHT = 605
RECESS_Y_MIN = -440
RECESS_Y_MAX = -324
RECESS_DEPTH = 62.0014
RAISED_WIDTH = 560
RAISED_HEIGHT = 20
UPPER_Y_MIN = 273
UPPER_Y_MAX = 413
MIDDLE_Y_MIN = -7
MIDDLE_Y_MAX = 248
LOWER_Y_MIN = -286
LOWER_Y_MAX = -31
FILLET_RADIUS = 5.08

base = s3d.box("MainSolid", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.pocket(base, s3d.rect(BASE_WIDTH, RECESS_Y_MAX - RECESS_Y_MIN), RECESS_DEPTH, on=base.face("top").move(y=(RECESS_Y_MIN + RECESS_Y_MAX) / 2))

upper = s3d.fillet(s3d.box("UpperRegion", RAISED_WIDTH, UPPER_Y_MAX - UPPER_Y_MIN, RAISED_HEIGHT), FILLET_RADIUS)
upper = s3d.at(upper, x=0, y=(UPPER_Y_MIN + UPPER_Y_MAX) / 2, z=BASE_HEIGHT)
middle = s3d.fillet(s3d.box("MiddleRegion", RAISED_WIDTH, MIDDLE_Y_MAX - MIDDLE_Y_MIN, RAISED_HEIGHT), FILLET_RADIUS)
middle = s3d.at(middle, x=0, y=(MIDDLE_Y_MIN + MIDDLE_Y_MAX) / 2, z=BASE_HEIGHT)
lower = s3d.fillet(s3d.box("LowerRegion", RAISED_WIDTH, LOWER_Y_MAX - LOWER_Y_MIN, RAISED_HEIGHT), FILLET_RADIUS)
lower = s3d.at(lower, x=0, y=(LOWER_Y_MIN + LOWER_Y_MAX) / 2, z=BASE_HEIGHT)
s3d.join(base, upper, middle, lower)