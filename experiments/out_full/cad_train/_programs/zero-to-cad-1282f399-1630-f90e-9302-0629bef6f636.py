import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 15.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 12.0
KEYWAY_OFFSET = KNOB_RADIUS - 5.0
SIDE_HOLE_DIAMETER = 4.0
SIDE_HOLE_OFFSET = KNOB_RADIUS - 8.0
CHAMFER_SIZE = 1.0
CUT_DEPTH = KEYWAY_OFFSET

base = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, shaft)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, CUT_DEPTH, KEYWAY_WIDTH), x=KEYWAY_OFFSET, y=CUT_DEPTH / 2, z=KNOB_HEIGHT / 2)
corner = s3d.at(s3d.cylinder("Keyway rounded corner", KEYWAY_WIDTH, CUT_DEPTH), x=KEYWAY_OFFSET + KEYWAY_DEPTH / 2, y=CUT_DEPTH / 2, z=KNOB_HEIGHT / 2 + KEYWAY_WIDTH / 2, rx=90)
s3d.join(keyway, corner)
s3d.cut(base, keyway)
s3d.hole(base, SIDE_HOLE_DIAMETER, depth=CUT_DEPTH, on=s3d.Frame((SIDE_HOLE_OFFSET, 0, KNOB_HEIGHT / 2), normal=(0, 1, 0)))
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")