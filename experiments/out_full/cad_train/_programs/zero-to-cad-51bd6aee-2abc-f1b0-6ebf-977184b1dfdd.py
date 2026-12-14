import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
WALL_THICKNESS = 2.0
CIRCLE_CUT_DIAMETER = 12.0
HINGE_GAP_WIDTH = 10.0
PIN_HOLE_DIAMETER = 5.0
MOUNT_PAD_DIAMETER = 15.0
MOUNT_PAD_DEPTH = 2.0
LATTICE_CELL = 5.0
RIB_THICKNESS = LATTICE_CELL / 4.0
INNER_LENGTH = BRACKET_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = BRACKET_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = BRACKET_THICKNESS - 2 * WALL_THICKNESS
CUTTER_EXTRA = WALL_THICKNESS

part = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.hole(part, CIRCLE_CUT_DIAMETER)
vertical = s3d.box("Vertical lattice cut", RIB_THICKNESS, INNER_WIDTH, INNER_HEIGHT)
vertical = s3d.at(vertical, on=s3d.grid(16, 1, LATTICE_CELL), z=4)
s3d.cut(part, vertical)
horizontal = s3d.box("Horizontal lattice cut", INNER_LENGTH, RIB_THICKNESS, INNER_HEIGHT)
horizontal = s3d.at(horizontal, on=s3d.grid(1, 6, LATTICE_CELL), z=4)
s3d.cut(part, horizontal)
slot = s3d.box("Hinge clearance slot", INNER_LENGTH + CUTTER_EXTRA, HINGE_GAP_WIDTH, BRACKET_WIDTH - 2 * WALL_THICKNESS)
slot = s3d.at(slot, x=BRACKET_LENGTH / 2 - INNER_LENGTH / 2, z=-(BRACKET_WIDTH - 2 * WALL_THICKNESS) / 2)
s3d.cut(part, slot)
pin_frame = s3d.Frame((0, 0, BRACKET_THICKNESS / 2), normal=(1, 0, 0))
s3d.hole(part, PIN_HOLE_DIAMETER, on=pin_frame)
pad = s3d.cylinder("Mounting pad recess", MOUNT_PAD_DIAMETER, MOUNT_PAD_DEPTH + CUTTER_EXTRA)
pad = s3d.at(pad, z=BRACKET_THICKNESS - MOUNT_PAD_DEPTH - CUTTER_EXTRA)
s3d.cut(part, pad)