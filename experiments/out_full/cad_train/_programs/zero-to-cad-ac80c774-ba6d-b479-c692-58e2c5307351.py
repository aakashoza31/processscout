import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_SPACING = 15.0
SLOT_DEPTH = WALL_THICKNESS

channel = s3d.extrude("channel", s3d.rect(CHANNEL_LENGTH, CHANNEL_WIDTH, r=FILLET_RADIUS), CHANNEL_HEIGHT)
inner_cavity = s3d.at(s3d.box("internal cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, inner_cavity)
front_opening = s3d.at(s3d.box("front opening", CHANNEL_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS, CHANNEL_HEIGHT - WALL_THICKNESS), y=-CHANNEL_WIDTH / 2 + WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(channel, front_opening)
slot_count = int((CHANNEL_LENGTH - 2 * WALL_THICKNESS) // SLOT_SPACING)
first_slot_x = -CHANNEL_LENGTH / 2 + WALL_THICKNESS + SLOT_SPACING
slot_frames = s3d.grid(slot_count + 1, 1, SLOT_SPACING).move(x=first_slot_x + slot_count * SLOT_SPACING / 2)
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH + WALL_THICKNESS), on=slot_frames, z=CHANNEL_HEIGHT - SLOT_DEPTH - WALL_THICKNESS)
s3d.cut(channel, slots)
