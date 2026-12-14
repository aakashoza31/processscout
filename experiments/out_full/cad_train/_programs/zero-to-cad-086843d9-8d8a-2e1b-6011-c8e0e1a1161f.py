import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
CHANNEL_LENGTH = 100.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLUMNS = 4
CHAMFER_SIZE = 1.0

channel = s3d.extrude("channel", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER_SIZE), CHANNEL_LENGTH)
s3d.pocket(channel, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), depth=CHANNEL_LENGTH + WALL_THICKNESS, on=channel.face("top"))
slot = s3d.extrude("slot_tool", s3d.rect(WALL_THICKNESS * 1.2, SLOT_WIDTH), SLOT_HEIGHT)
slot = s3d.at(slot, x=OUTER_WIDTH / 2 - WALL_THICKNESS * 0.6, y=0, z=(CHANNEL_LENGTH - SLOT_HEIGHT) / 2)
s3d.cut(channel, slot)
hole_frames = s3d.grid(HOLE_ROWS, HOLE_COLUMNS, (OUTER_HEIGHT - 2 * WALL_THICKNESS) / (HOLE_ROWS + 1), (CHANNEL_LENGTH - 2 * WALL_THICKNESS) / (HOLE_COLUMNS + 1), on=s3d.Frame((0, 0, CHANNEL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
