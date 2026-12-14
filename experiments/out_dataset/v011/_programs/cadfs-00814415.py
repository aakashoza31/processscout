import sand3d as s3d

BODY_RADIUS = 14.05
BODY_HEIGHT = 17.1
PIN_RADIUS = 2.5
PIN_HEIGHT = 15.0
RADIAL_SEGMENTS = 96

body = s3d.cylinder("Part", BODY_RADIUS * 2, BODY_HEIGHT)
pin = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_HEIGHT), z=BODY_HEIGHT)
s3d.join(body, pin)