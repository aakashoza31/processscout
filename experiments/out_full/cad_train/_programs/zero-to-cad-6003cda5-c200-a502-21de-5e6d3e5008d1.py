import sand3d as s3d

KNOB_DIAMETER = 45.0
KNOB_HEIGHT = 20.0
PROTRUSION_WIDTH = 12.0
PROTRUSION_HEIGHT = 8.0
PROTRUSION_OFFSET = 5.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 1.2

base = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
protrusion = s3d.box("protrusion", PROTRUSION_WIDTH, PROTRUSION_HEIGHT, KNOB_HEIGHT)
protrusion = s3d.at(protrusion, x=PROTRUSION_OFFSET, z=KNOB_HEIGHT)
s3d.fillet(protrusion, FILLET_RADIUS, edges="top")
s3d.join(base, protrusion)
slot = s3d.box("slot tool", SLOT_DEPTH + 2, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=PROTRUSION_OFFSET + PROTRUSION_WIDTH / 2 - SLOT_DEPTH / 2, z=KNOB_HEIGHT + KNOB_HEIGHT / 2 - SLOT_LENGTH / 2)
s3d.cut(base, slot)