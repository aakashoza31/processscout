import sand3d as s3d

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
CHANNEL_WIDTH = 20.0
CHANNEL_HEIGHT = 4.0
CHANNEL_DEPTH = 3.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 5.0
SLOT_MARGIN = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
SLOT_SPACING = (BRACKET_LENGTH - 2 * SLOT_MARGIN - 3 * SLOT_LENGTH) / 2.0

base = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, r=FILLET_RADIUS), BRACKET_THICKNESS)
s3d.hole(base, BRACKET_WIDTH / 2.0)
s3d.pocket(base, s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), depth=CHANNEL_DEPTH)
slot_step = SLOT_SPACING + SLOT_LENGTH
slot_frames = s3d.grid(3, 1, slot_step).move(x=-slot_step)
slots = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS + 2.0), on=slot_frames)
s3d.cut(base, slots)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom", angle=30.0)