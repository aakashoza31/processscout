import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 4.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
CENTRAL_HOLE_DIAMETER = 10.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = WALL_THICKNESS + 0.5
CHAMFER_SIZE = 0.8

knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.hole(knob, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(knob, CHAMFER_SIZE, angle=30)
groove = s3d.cylinder("groove cutter", KNOB_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.at(groove, z=(KNOB_HEIGHT - GROOVE_DEPTH) / 2)
s3d.cut(knob, groove)
slot = s3d.box("side slot cutter", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=-(KNOB_DIAMETER / 2 + SLOT_DEPTH / 2), z=KNOB_HEIGHT / 2)
s3d.cut(knob, slot)