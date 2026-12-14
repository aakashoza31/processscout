import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 12.0
PIN_RADIUS = 5.0
PIN_HEIGHT = 8.0
BEVEL_DISTANCE = 1.0
SLOT_MARGIN = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = KNOB_HEIGHT + 2.0
SLOT_CENTER_Z = KNOB_HEIGHT / 2.0
SLOT_RADIUS = KNOB_RADIUS - SLOT_MARGIN

base = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
pin = s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_HEIGHT)
pin = s3d.at(pin, z=KNOB_HEIGHT)
s3d.chamfer(pin, BEVEL_DISTANCE, edges="top", angle=45)
s3d.join(base, pin)
slot = s3d.box("underside slot", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
slot = s3d.at(slot, z=SLOT_CENTER_Z - SLOT_DEPTH)
slots = s3d.at(slot, on=s3d.ring(6, SLOT_RADIUS))
s3d.cut(base, slots)