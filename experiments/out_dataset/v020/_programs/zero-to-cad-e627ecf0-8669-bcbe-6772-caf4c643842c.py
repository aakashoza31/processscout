import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 45.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 30.0
BASE_FLAT_HEIGHT = 8.0
GROOVE_RADIUS = 1.0
GROOVE_OFFSET = 3.0
GROOVE_TURNS = 3
CHAMFER_SIZE = 1.0
THREAD_HOLE_DIAMETER = 8.0
THREAD_HOLE_DEPTH = SHAFT_LENGTH + 5.0

body = s3d.at(s3d.cylinder("Knob", OUTER_RADIUS * 2, KNOB_HEIGHT), z=SHAFT_LENGTH / 2)
s3d.pocket(body, s3d.rect(OUTER_RADIUS * 2 + 2, BASE_FLAT_HEIGHT), depth=BASE_FLAT_HEIGHT, on=body.face("bottom"))
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=0)
s3d.chamfer(shaft, CHAMFER_SIZE, edges="bottom")
s3d.join(body, shaft)
groove_path = s3d.helix((OUTER_RADIUS - GROOVE_OFFSET) * 2, KNOB_HEIGHT / GROOVE_TURNS, KNOB_HEIGHT)
groove = s3d.sweep("TwistedGrooveCutter", s3d.circle(GROOVE_RADIUS * 2), groove_path)
s3d.at(groove, z=SHAFT_LENGTH / 2)
s3d.cut(body, groove)
s3d.hole(body, THREAD_HOLE_DIAMETER, depth=THREAD_HOLE_DEPTH, on=body.face("top"))