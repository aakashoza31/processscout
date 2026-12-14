import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 20.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 1.0
SLOT_LENGTH = 10.0
SLOT_WIDTH = 2.0
SLOT_SPACING = 12.0
NUMBER_OF_SLOTS = 4
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 2.0
CHAMFER_DIST = 0.5

body = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_HEIGHT, CHANNEL_WIDTH)
s3d.at(body, y=2.5, z=2)
s3d.chamfer(body, CHAMFER_DIST)
cavity = s3d.box("Cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS)
s3d.at(cavity, y=2.5, z=3)
s3d.cut(body, cavity)
tabs = s3d.at(s3d.box("Mounting tabs", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), on=s3d.grid(2, 1, CHANNEL_LENGTH / 2), y=-13.5)
s3d.join(body, tabs)
slots = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, WALL_THICKNESS + 0.2 + WALL_THICKNESS), on=s3d.grid(NUMBER_OF_SLOTS, 1, SLOT_SPACING), y=2.5, z=21.9)
s3d.cut(body, slots)