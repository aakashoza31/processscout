import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 30.0
KNURL_COUNT = 12
KNURL_RADIUS = 0.8
KNURL_HEIGHT = 3.0

base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
knurls = s3d.at(s3d.cylinder("knurls", KNURL_RADIUS * 2, KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, KNOB_OUTER_RADIUS), z=0)
s3d.join(base, knurls)
