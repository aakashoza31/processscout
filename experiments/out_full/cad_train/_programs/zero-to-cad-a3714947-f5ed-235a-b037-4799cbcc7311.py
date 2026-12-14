import sand3d as s3d

KNOB_DIAMETER = 40.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CLEARANCE_DIAMETER = 10.0
SLOT_WIDTH = WALL_THICKNESS * 2
SLOT_HEIGHT = KNOB_HEIGHT * 0.6
KNURL_ROWS = 3
KNURL_COLS = 4
KNURL_DIAMETER = 2.0
KNURL_DEPTH = 1.0
FILLET_RADIUS = 1.5

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.hole(body, CLEARANCE_DIAMETER)
s3d.fillet(body, FILLET_RADIUS, edges="top")
slot = s3d.box("slot", SLOT_WIDTH, KNOB_DIAMETER, SLOT_HEIGHT)
slot = s3d.at(slot, x=KNOB_DIAMETER / 2 - SLOT_WIDTH / 2, z=-SLOT_HEIGHT / 2)
s3d.cut(body, slot)
recess = s3d.cylinder("knurl recess", KNURL_DIAMETER, KNURL_DEPTH)
recess = s3d.at(recess, z=KNOB_HEIGHT - KNURL_DEPTH)
s3d.cut(body, s3d.at(recess, on=s3d.grid(KNURL_COLS, KNURL_ROWS, KNOB_DIAMETER / (KNURL_COLS + 1), KNOB_DIAMETER / (KNURL_ROWS + 1))))