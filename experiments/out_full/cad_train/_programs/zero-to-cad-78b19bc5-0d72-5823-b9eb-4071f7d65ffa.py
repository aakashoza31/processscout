import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 5.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_HEIGHT = KNOB_HEIGHT
KNURL_COUNT = 12
BEVEL_RADIUS = 0.8

base = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
s3d.fillet(base, BEVEL_RADIUS, edges="top bottom")
ribs = s3d.at(s3d.box("knurl rib", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT), z=KNOB_HEIGHT / 2, on=s3d.ring(KNURL_COUNT, KNOB_RADIUS - KNURL_DEPTH / 2))
s3d.join(base, ribs)