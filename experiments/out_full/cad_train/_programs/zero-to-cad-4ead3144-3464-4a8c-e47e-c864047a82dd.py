import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
SHEET_THICKNESS = 4.0
HEM_HEIGHT = 8.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 20.0
NUM_SLOTS = 3
SLOT_OFFSET_FROM_EDGE = 6.0
MOUNT_TAB_LENGTH = 20.0
MOUNT_TAB_WIDTH = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 12.0
BEND_RELIEF = 1.0

bracket = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, SHEET_THICKNESS)
s3d.at(bracket, y=-2, z=8)
tab = s3d.box("Mount tab", SHEET_THICKNESS, MOUNT_TAB_WIDTH, MOUNT_TAB_LENGTH)
s3d.at(tab, x=41.99, y=-2, z=0)
s3d.join(bracket, tab)
s3d.hole(bracket, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).move(x=42, y=-8, z=10).turn(ry=90))
slots = s3d.extrude("Slot cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SHEET_THICKNESS + 2 * BEND_RELIEF)
slots = s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(y=10, z=7).turn(rz=90))
s3d.cut(bracket, slots)
hem = s3d.box("Hem flange", BRACKET_LENGTH, SHEET_THICKNESS, HEM_HEIGHT)
s3d.at(hem, y=20, z=6)
s3d.join(bracket, hem)
s3d.soften(bracket, BEND_RELIEF, angle=30)