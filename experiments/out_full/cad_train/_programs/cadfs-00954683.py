import sand3d as s3d

BODY_WIDTH = 100.0
BODY_DEPTH = 100.0
BODY_HEIGHT = 100.0
UPPER_CUT_DEPTH = 40.0
UPPER_CUT_Y_MIN = -50.0
UPPER_CUT_Y_MAX = 30.0
FIRST_NOTCH_WIDTH = 60.0
FIRST_NOTCH_HEIGHT = 40.0
SECOND_NOTCH_WIDTH = 50.0
SECOND_NOTCH_HEIGHT = 40.0

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
upper_cut = s3d.at(s3d.box("UpperCut", BODY_WIDTH, UPPER_CUT_Y_MAX - UPPER_CUT_Y_MIN, UPPER_CUT_DEPTH), y=(UPPER_CUT_Y_MIN + UPPER_CUT_Y_MAX) / 2, z=60.0)
body = s3d.cut(body, upper_cut)
first_notch = s3d.at(s3d.box("FirstNotch", FIRST_NOTCH_WIDTH, BODY_DEPTH + 2.0, FIRST_NOTCH_HEIGHT), z=25.0)
body = s3d.cut(body, first_notch)
second_notch = s3d.at(s3d.box("SecondNotch", BODY_WIDTH + 2.0, SECOND_NOTCH_WIDTH, SECOND_NOTCH_HEIGHT), z=25.0)
body = s3d.cut(body, second_notch)