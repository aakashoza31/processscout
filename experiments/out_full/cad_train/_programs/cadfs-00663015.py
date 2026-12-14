import sand3d as s3d

BASE_HALF_X = 8
BASE_HALF_Y = 6
BASE_THICKNESS = 1.75
UPPER_HALF_SIDE = 5.25
UPPER_HEIGHT = 3
PIN_OFFSET = 6.25
PIN_RADIUS = 0.25
PIN_LENGTH = 5

base = s3d.box("Base", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_THICKNESS)
upper = s3d.at(s3d.box("UpperBlock", 2 * UPPER_HALF_SIDE, 2 * UPPER_HALF_SIDE, UPPER_HEIGHT), z=BASE_THICKNESS)
pins = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_LENGTH), on=s3d.grid(2, 1, 2 * PIN_OFFSET), z=-PIN_LENGTH)
s3d.join(base, upper, pins)