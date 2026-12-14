import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 10.0
KNURL_COUNT = 12
KNURL_WIDTH = 3.0
KNURL_THICKNESS = 2.0
KNURL_HEIGHT = 2.0
KEYWAY_WIDTH = 12.0
KEYWAY_DEPTH = 6.0
KEYWAY_HEIGHT = 8.0
CHAMFER_SIZE = 0.8

body = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
recess = s3d.at(s3d.cylinder("Top recess cutter", 2 * (KNOB_RADIUS - CHAMFER_SIZE), CHAMFER_SIZE + 0.2), z=KNOB_HEIGHT - CHAMFER_SIZE)
s3d.cut(body, recess)
shaft = s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT)
s3d.join(body, shaft)
ridges = s3d.at(s3d.box("Knurl", KNURL_WIDTH, KNURL_THICKNESS, KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, KNOB_RADIUS), z=KNOB_HEIGHT - KNURL_HEIGHT)
s3d.join(body, ridges)
keyway = s3d.at(s3d.box("Keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, KEYWAY_HEIGHT + 0.2), z=KEYWAY_HEIGHT / 2)
s3d.cut(body, keyway)