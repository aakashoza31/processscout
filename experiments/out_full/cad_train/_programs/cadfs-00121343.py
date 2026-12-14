import sand3d as s3d

WIDTH = 44.45
LENGTH = 76.2
BASE_DEPTH = 12.7
PIN_RADIUS = 2.54
PIN_HEIGHT = 12.7
PIN_X_OFFSET = 12.7
PIN_Y_START = -29.21
PIN_Y_STEP = 25.4
PIN_COUNT = 3
CUT_RADIUS = 2.54
CUT_DEPTH = 12.7

base = s3d.box("Part", WIDTH, LENGTH, BASE_DEPTH)
pins = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_HEIGHT), on=s3d.grid(2, PIN_COUNT, 2 * PIN_X_OFFSET, PIN_Y_STEP).move(y=PIN_Y_START + PIN_Y_STEP, z=BASE_DEPTH))
s3d.join(base, pins)

left_bore = s3d.at(s3d.cylinder("bore", 2 * CUT_RADIUS, CUT_DEPTH), x=-11.38, y=-LENGTH / 2 + CUT_DEPTH / 2, z=5.54, rx=90)
right_bore = s3d.at(s3d.cylinder("bore", 2 * CUT_RADIUS, CUT_DEPTH), x=10.91, y=-LENGTH / 2 + CUT_DEPTH / 2, z=6.51, rx=90)
s3d.cut(base, left_bore, right_bore)