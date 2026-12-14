import sand3d as s3d

KNOB_DIAMETER = 50.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
HOLE_COLS = 3
PIN_HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 3.0

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.fillet(knob, FILLET_RADIUS, edges="top bottom")
s3d.hole(knob, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
s3d.hole(knob, PIN_HOLE_DIAMETER)
overrun = KNOB_DIAMETER / 128
slot = s3d.box("Side slot cutter", SLOT_DEPTH + overrun, SLOT_WIDTH, KNOB_HEIGHT + 2 * overrun)
slot = s3d.at(slot, x=KNOB_DIAMETER / 2 - SLOT_DEPTH / 2 + overrun / 2, z=-overrun)
s3d.cut(knob, slot)