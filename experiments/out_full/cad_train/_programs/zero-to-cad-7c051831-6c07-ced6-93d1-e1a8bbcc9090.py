import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_BODY_HEIGHT = 15.0
SHOULDER_RADIUS = 40.0
SHOULDER_HEIGHT = 5.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 20.0
SET_SCREW_RADIUS = 2.5
SET_SCREW_OFFSET = 10.0
KNURL_DEPTH = 2.0
KNURL_WIDTH = 2.0
KNURL_COVERAGE_ANGLE = 270.0
KNURL_PITCH_ANGLE = 5.0
CHAMFER_SIZE = 0.5

knob = s3d.at(s3d.cylinder("Knob body", KNOB_RADIUS * 2, KNOB_BODY_HEIGHT), z=SHAFT_LENGTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_HEIGHT), z=SHAFT_LENGTH + KNOB_BODY_HEIGHT)
shaft = s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
s3d.join(knob, shoulder, shaft)
s3d.hole(knob, SET_SCREW_RADIUS * 2, depth=SHOULDER_HEIGHT * 2, on=(SET_SCREW_OFFSET, 0))
knurl_tool = s3d.box("Knurl cutter", KNURL_DEPTH, KNURL_WIDTH, SHOULDER_HEIGHT)
knurl_frames = s3d.ring(int(KNURL_COVERAGE_ANGLE / KNURL_PITCH_ANGLE), SHOULDER_RADIUS - KNURL_DEPTH / 2, angle=KNURL_COVERAGE_ANGLE).move(z=SHAFT_LENGTH + KNOB_BODY_HEIGHT)
s3d.cut(knob, s3d.at(knurl_tool, on=knurl_frames))
s3d.chamfer(knob, CHAMFER_SIZE, edges="top")