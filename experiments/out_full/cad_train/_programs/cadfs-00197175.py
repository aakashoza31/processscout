import sand3d as s3d

PLATE_LENGTH = 200.0
PLATE_WIDTH = 100.0
PLATE_THICKNESS = 30.0
CORNER_RADIUS = 20.0
SLOT_START_X = 111.0 - 85.85
SLOT_END_X = 260.69 - 85.85
SLOT_CENTER_Y = 50.0
SLOT_RADIUS = 10.0
CHANNEL_RADIUS = 5.0
POCKET_DEPTH = 20.0

plate_profile = s3d.poly([
    (-PLATE_LENGTH / 2, -PLATE_WIDTH / 2),
    (PLATE_LENGTH / 2, -PLATE_WIDTH / 2),
    (PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CORNER_RADIUS),
    s3d.arc(center=(PLATE_LENGTH / 2 - CORNER_RADIUS, PLATE_WIDTH / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-PLATE_LENGTH / 2, PLATE_WIDTH / 2),
])
plate = s3d.extrude("Plate", plate_profile, PLATE_THICKNESS)
slot_x0 = SLOT_START_X - PLATE_LENGTH / 2
slot_x1 = SLOT_END_X - PLATE_LENGTH / 2
slot_y = SLOT_CENTER_Y - PLATE_WIDTH / 2
channel = s3d.extrude("Through_channel", s3d.slot(slot_x1 - slot_x0 + 2 * CHANNEL_RADIUS, 2 * CHANNEL_RADIUS), PLATE_THICKNESS)
channel = s3d.at(channel, x=(slot_x0 + slot_x1) / 2, y=slot_y)
s3d.cut(plate, channel)
pocket_tool = s3d.extrude("Wide_recess", s3d.slot(slot_x1 - slot_x0 + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, x=(slot_x0 + slot_x1) / 2, y=slot_y, z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(plate, pocket_tool)