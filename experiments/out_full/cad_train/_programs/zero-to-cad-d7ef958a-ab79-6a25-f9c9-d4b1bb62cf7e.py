import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 45.0
KNURL_WIDTH = 4
KNURL_DEPTH = 2
KNURL_HEIGHT = 2
KNURL_X = KNOB_OUTER_RADIUS - 1

base = s3d.at(s3d.cylinder("knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT), z=-KNOB_HEIGHT / 2)
knurl = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT), x=KNURL_X, z=-KNURL_HEIGHT / 2)
s3d.join(base, knurl)