import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_TOTAL_HEIGHT = 20.0
BASE_HEIGHT = 5.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = KNOB_TOTAL_HEIGHT - BASE_HEIGHT
THREAD_RADIUS = SHAFT_RADIUS - 1.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_SPACING_DEG = 30
CHAMFER_SIZE = 0.5
NOTCH_WIDTH = KNOB_OUTER_RADIUS * 0.8
NOTCH_HEIGHT = BASE_HEIGHT

body = s3d.cylinder("knob", KNOB_OUTER_RADIUS * 2, BASE_HEIGHT)
notch = s3d.box("notch cutter", NOTCH_WIDTH, NOTCH_HEIGHT, BASE_HEIGHT + CHAMFER_SIZE * 4)
s3d.at(notch, y=KNOB_OUTER_RADIUS / 2, z=-(CHAMFER_SIZE * 4) / 2)
s3d.cut(body, notch)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, shaft)
s3d.hole(body, THREAD_RADIUS * 2)
knurls = s3d.box("knurl cutter", KNURL_DEPTH, KNURL_WIDTH, KNOB_TOTAL_HEIGHT + CHAMFER_SIZE * 4)
s3d.cut(body, s3d.at(knurls, z=-(CHAMFER_SIZE * 4) / 2, on=s3d.ring(12, KNOB_OUTER_RADIUS - KNURL_DEPTH / 2, start=0, angle=360)))
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")