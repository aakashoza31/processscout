import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 40.0
CHANNEL_WIDTH = 30.0
WALL_THICKNESS = 2.0
OUTER_WIDTH = CHANNEL_WIDTH + 2 * WALL_THICKNESS
OUTER_HEIGHT = CHANNEL_HEIGHT + 2 * WALL_THICKNESS
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET_FROM_BOTTOM = 5.0
M5_HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
CHAMFER_DISTANCE = 0.5

channel = s3d.box("Channel", OUTER_WIDTH, OUTER_HEIGHT, CHANNEL_LENGTH)
s3d.chamfer(channel, CHAMFER_DISTANCE)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_height, inner_length), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
slot_center_z = -OUTER_HEIGHT / 2 + SLOT_OFFSET_FROM_BOTTOM + SLOT_HEIGHT / 2
slot_center_x = -OUTER_WIDTH / 2 + WALL_THICKNESS / 2
slot_cutter = s3d.at(s3d.box("Slot cutter", WALL_THICKNESS + 4.0, SLOT_WIDTH, SLOT_HEIGHT), x=slot_center_x, y=0, z=slot_center_z + CHANNEL_LENGTH / 2)
s3d.cut(channel, slot_cutter)
s3d.hole(channel, M5_HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING, on=channel.face("bottom")), depth=WALL_THICKNESS + 4.0)