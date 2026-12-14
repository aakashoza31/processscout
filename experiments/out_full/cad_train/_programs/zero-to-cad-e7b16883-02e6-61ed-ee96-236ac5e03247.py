import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 12.0
GRIP_WIDTH = 10.0
GRIP_DEPTH = 5.0
GRIP_OFFSET = 15.0
SHAFT_RADIUS = 12.0
SHAFT_HEIGHT = 20.0
DETENT_RADIUS = 3.0
DETENT_DEPTH = 6.0
CHAMFER_DIST = 1.0

knob = s3d.cylinder("Knob", OUTER_RADIUS * 2, KNOB_HEIGHT)
s3d.pocket(knob, s3d.rect(GRIP_WIDTH, GRIP_DEPTH), depth=KNOB_HEIGHT / 2, on=knob.face("top").move(x=-GRIP_OFFSET))
s3d.pocket(knob, s3d.rect(GRIP_WIDTH, GRIP_DEPTH), depth=KNOB_HEIGHT / 2, on=knob.face("top").move(x=GRIP_OFFSET))
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, shaft)
s3d.hole(knob, DETENT_RADIUS * 2, depth=DETENT_DEPTH, on=knob.face("top"))
s3d.chamfer(knob, CHAMFER_DIST, edges="bottom")