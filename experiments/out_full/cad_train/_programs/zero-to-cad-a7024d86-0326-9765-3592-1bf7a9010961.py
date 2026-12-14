import sand3d as s3d

KNOB_LENGTH = 80.0
KNOB_WIDTH = 40.0
KNOB_HEIGHT = 15.0
REAR_FILLET_RADIUS = 5.0
FRONT_CHAMFER_DEPTH = 1.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 10.0
SLOT_DEPTH = 12.0
SLOT_SPACING = 12.0
NUM_SLOTS = 5

body = s3d.box("Knob", KNOB_LENGTH, KNOB_WIDTH, KNOB_HEIGHT)
body = s3d.fillet(body, REAR_FILLET_RADIUS, edges="side")
body = s3d.chamfer(body, FRONT_CHAMFER_DEPTH, edges="top")
slots = s3d.box("Finger slot", SLOT_DEPTH + SLOT_DEPTH / 100, SLOT_WIDTH, SLOT_HEIGHT)
slots = s3d.at(slots, x=KNOB_LENGTH / 2 - SLOT_DEPTH / 2, z=KNOB_HEIGHT / 2)
s3d.cut(body, s3d.at(slots, on=s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING)))