import sand3d as s3d

BASE_RADIUS = 15.0
BASE_DEPTH = 2.0
PIN_CIRCLE_RADIUS = 14.0
PIN_RADIUS = 0.5
PIN_HEIGHT = 2.0
PIN_COUNT = 12

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_DEPTH)
pins = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_HEIGHT), on=s3d.ring(PIN_COUNT, PIN_CIRCLE_RADIUS), z=BASE_DEPTH)
s3d.join(part, pins)
