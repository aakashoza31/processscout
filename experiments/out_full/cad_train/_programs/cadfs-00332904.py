import sand3d as s3d

LENGTH = 133.35 * 2
WIDTH = 9.525 * 2
HEIGHT = 50.8
PIN_RADIUS = 4.7625
PIN_LENGTH = 9.525
PIN_HEIGHT_LEFT = 25.42
PIN_HEIGHT_RIGHT = 25.4

body = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
pin = s3d.cylinder("pin", PIN_RADIUS * 2, PIN_LENGTH)
left_pin = s3d.at(s3d.copy(pin), x=-LENGTH / 2 - PIN_LENGTH, z=PIN_HEIGHT_LEFT, ry=90)
right_pin = s3d.at(pin, x=LENGTH / 2, z=PIN_HEIGHT_RIGHT, ry=90)
s3d.join(body, left_pin, right_pin)