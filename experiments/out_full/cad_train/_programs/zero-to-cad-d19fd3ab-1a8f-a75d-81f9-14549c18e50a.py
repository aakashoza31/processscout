import sand3d as s3d

KNOB_LENGTH = 40.0
BASE_RADIUS = 15.0
WAVINESS_AMPLITUDE = 3.0
WAVINESS_FREQUENCY = 2
SET_SCREW_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 8.0
SLOT_DEPTH = 3.0

profile = [(0, 0), (BASE_RADIUS, 0), (18, 5), (15, 10), (12, 15), (15, 20), (18, 25), (15, 30), (12, 35), (15, 39.5), (14.5, KNOB_LENGTH), (0, KNOB_LENGTH)]
knob = s3d.revolve("Knob", profile)
s3d.pocket(knob, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=knob.face("top"))
s3d.hole(knob, SET_SCREW_DIAMETER, on=s3d.Frame((0, 0, KNOB_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)), depth=BASE_RADIUS * 2)