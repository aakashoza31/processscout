import sand3d as s3d

HALF_WIDTH = 43.82
HALF_DEPTH = 44.45
BASE_HEIGHT = 25.4
PIN_RADIUS = 2.1209
PIN_HEIGHT = 25.4

part = s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BASE_HEIGHT)
pins = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), x=-25.52, y=22.56, z=BASE_HEIGHT)
second_pin = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), x=-24.38, y=-23.07, z=BASE_HEIGHT)
s3d.join(part, pins, second_pin)