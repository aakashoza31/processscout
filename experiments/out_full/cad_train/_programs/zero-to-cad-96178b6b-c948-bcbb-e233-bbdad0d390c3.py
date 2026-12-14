import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 10.0
GRIP_DIAMETER = 12.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_SPACING = 8.0
NUM_SLOTS = 4
SHELL_THICKNESS = 1.0

body = s3d.box("GearShiftLever", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS)
s3d.pocket(body, s3d.rect(LEVER_LENGTH - 2 * SHELL_THICKNESS, LEVER_WIDTH - 2 * SHELL_THICKNESS), depth=LEVER_THICKNESS - SHELL_THICKNESS, on=body.face("top"))
slots = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SHELL_THICKNESS * 2)
frames = s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(y=LEVER_WIDTH / 2, z=LEVER_THICKNESS / 2).turn(rx=90)
s3d.cut(body, s3d.at(slots, on=frames))