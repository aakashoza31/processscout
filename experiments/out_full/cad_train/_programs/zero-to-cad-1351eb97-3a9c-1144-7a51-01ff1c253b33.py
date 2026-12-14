import sand3d as s3d
KNOB_RADIUS = 25.0
KNOB_HEIGHT_TOTAL = 30.0
KNOB_BASE_HEIGHT = 5.0
SHAFT_RADIUS = 7.0
SHAFT_HEIGHT = 8.0
POCKET_RADIUS = 5.0
POCKET_DEPTH = 3.0
FILLET_RADIUS = 0.5
BODY_HEIGHT = KNOB_HEIGHT_TOTAL - KNOB_BASE_HEIGHT
body = s3d.cylinder("Knob", KNOB_RADIUS * 2, BODY_HEIGHT)
base = s3d.box("Base", KNOB_RADIUS * 2, KNOB_BASE_HEIGHT, KNOB_BASE_HEIGHT)
body = s3d.join(body, base)
s3d.hole(body, POCKET_RADIUS * 2, depth=POCKET_DEPTH, on=(KNOB_RADIUS - POCKET_RADIUS, KNOB_HEIGHT_TOTAL / 2))
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=BODY_HEIGHT)
body = s3d.join(body, shaft)
s3d.fillet(body, FILLET_RADIUS, edges="top")