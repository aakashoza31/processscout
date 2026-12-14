import sand3d as s3d

KNOB_DIAMETER = 40.0
KNOB_HEIGHT = 30.0
RELIEF_SIZE = 20.0
RELIEF_DEPTH = 5.0
PIN_HOLE_RADIUS = 3.0
PIN_HOLE_OFFSET = 12.0

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.pocket(knob, s3d.rect(RELIEF_SIZE, RELIEF_SIZE), depth=RELIEF_DEPTH + KNOB_DIAMETER / 2, on=knob.face("top"))
s3d.hole(knob, 2 * PIN_HOLE_RADIUS, on=s3d.Frame((0, PIN_HOLE_OFFSET, KNOB_HEIGHT / 2), (1, 0, 0), (0, 1, 0)))