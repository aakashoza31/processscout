import sand3d as s3d

BASE_WIDTH = 52.0
BASE_DEPTH = 52.0
BASE_HEIGHT = 5.0
UPPER_WIDTH = 42.0
UPPER_DEPTH = 42.0
UPPER_Y_MIN = -16.0
UPPER_Y_MAX = 26.0
UPPER_HEIGHT = 24.5
NOTCH_RADIUS = 11.1
NOTCH_CENTER_Y = 5.0
NOTCH_FRONT_Y = UPPER_Y_MIN
BOLT_X = 15.5
BOLT_Y_FRONT = -10.5
BOLT_Y_BACK = 20.5
BOLT_RADIUS = 1.6

upper_center_y = (UPPER_Y_MIN + UPPER_Y_MAX) / 2
base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("upper", UPPER_WIDTH, UPPER_DEPTH, UPPER_HEIGHT), y=upper_center_y, z=BASE_HEIGHT)
s3d.join(base, upper)
s3d.hole(base, 2 * NOTCH_RADIUS, depth=UPPER_HEIGHT, on=s3d.Frame((0, NOTCH_CENTER_Y, BASE_HEIGHT)))
channel_length = NOTCH_CENTER_Y - NOTCH_FRONT_Y
channel = s3d.at(s3d.box("channel", 2 * NOTCH_RADIUS, channel_length, UPPER_HEIGHT), y=NOTCH_FRONT_Y + channel_length / 2, z=BASE_HEIGHT)
s3d.cut(base, channel)
s3d.hole(base, 2 * BOLT_RADIUS, depth=UPPER_HEIGHT, on=[(-BOLT_X, BOLT_Y_FRONT), (BOLT_X, BOLT_Y_FRONT), (-BOLT_X, BOLT_Y_BACK), (BOLT_X, BOLT_Y_BACK)])