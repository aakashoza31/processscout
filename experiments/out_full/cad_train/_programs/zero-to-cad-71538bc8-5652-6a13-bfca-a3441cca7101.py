import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_THICKNESS = 15.0
KNURL_WIDTH = 4.0
KNURL_HEIGHT = 6.0
KNURL_DEPTH = 2.0

base = s3d.cylinder("base", 2 * KNOB_RADIUS, KNOB_THICKNESS)
base = s3d.at(base, z=KNURL_HEIGHT / 2)
knurl = s3d.box("knurl", KNURL_DEPTH, KNURL_WIDTH, KNURL_HEIGHT)
knurl = s3d.at(knurl, x=KNURL_DEPTH / 2, z=0)
s3d.join(base, knurl)
