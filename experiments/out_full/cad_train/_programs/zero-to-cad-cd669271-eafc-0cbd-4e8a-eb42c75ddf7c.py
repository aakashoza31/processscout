import sand3d as s3d

MAJOR_AXIS = 80.0
MINOR_AXIS = 50.0
OUTER_THICKNESS = 5.0
SHELL_THICKNESS = 1.0
SLOT_WIDTH = 2.0
SLOT_SPACING = 5.0
NUM_SLOTS = 6
SLOT_LENGTH = MINOR_AXIS - 10.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0

base = s3d.extrude("EllipticalShell", s3d.ellipse(MAJOR_AXIS, MINOR_AXIS), OUTER_THICKNESS)
cavity_profile = s3d.offset(s3d.ellipse(MAJOR_AXIS, MINOR_AXIS), -SHELL_THICKNESS)
cavity = s3d.extrude("CavityCutter", cavity_profile, OUTER_THICKNESS - 2 * SHELL_THICKNESS, on=s3d.Frame((0, 0, SHELL_THICKNESS)))
s3d.cut(base, cavity)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_LENGTH, chamfer=CHAMFER_SIZE)
slots = s3d.extrude("SlotCutter", slot_profile, OUTER_THICKNESS + 2 * OUTER_THICKNESS, on=s3d.Frame((0, 0, -OUTER_THICKNESS)))
s3d.cut(base, s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))