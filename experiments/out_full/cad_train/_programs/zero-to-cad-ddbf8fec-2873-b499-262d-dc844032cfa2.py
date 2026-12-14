import sand3d as s3d
KNOB_BASE_RADIUS = 30.0
KNOB_BASE_HEIGHT = 15.0
TURNED_RADIUS = 35.0
TURNED_HEIGHT = 5.0
KNURL_BUMP_RADIUS = 1.5
KNURL_BUMP_HEIGHT = 3.0
KNURL_COUNT = 24
THREAD_CORE_RADIUS = 6.0
THREAD_LENGTH = 20.0
base = s3d.cylinder("base", KNOB_BASE_RADIUS * 2, KNOB_BASE_HEIGHT)
shoulder = s3d.at(s3d.cylinder("shoulder", TURNED_RADIUS * 2, TURNED_HEIGHT), z=KNOB_BASE_HEIGHT)
core = s3d.cylinder("thread core", THREAD_CORE_RADIUS * 2, THREAD_LENGTH)
bumps = s3d.at(s3d.cylinder("knurl bump", KNURL_BUMP_RADIUS * 2, KNURL_BUMP_HEIGHT), on=s3d.ring(KNURL_COUNT, TURNED_RADIUS), z=KNOB_BASE_HEIGHT + TURNED_HEIGHT / 2)
knob = s3d.join(base, shoulder, core, bumps)