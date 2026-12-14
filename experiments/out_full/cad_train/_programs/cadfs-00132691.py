import sand3d as s3d

PLATE_RADIUS = 44.45
PLATE_THICKNESS = 1.5875
PIN_RADIUS = 3.175
PIN_OFFSET = 31.75
PIN_HEIGHT = 7.9375

part = s3d.cylinder("Part", PLATE_RADIUS * 2, PLATE_THICKNESS)
pins = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_HEIGHT), on=s3d.grid(2, 1, PIN_OFFSET * 2))
s3d.join(part, pins)