import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAM = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
CHANNEL_WIDTH = 6.0
CHANNEL_DEPTH = 8.0
CHANNEL_SEG_LEN = 30.0
CHANNEL_SPACING = 8.0
COUNTERSINK_HOLE_DIAM = 4.0
COUNTERSINK_DIAM = 8.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 6.0
RIB_THICKNESS = 3.0

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE)
mount_pitch_x = BLOCK_LENGTH - MOUNT_HOLE_SPACING_X
mount_pitch_y = BLOCK_WIDTH - MOUNT_HOLE_SPACING_Y
s3d.hole(base, MOUNT_HOLE_DIAM, on=s3d.grid(2, 2, mount_pitch_x, mount_pitch_y))
channel_cut = s3d.extrude("horizontal_channel", s3d.rect(CHANNEL_SEG_LEN, CHANNEL_WIDTH), CHANNEL_DEPTH + CHAMFER_SIZE)
channel_cut = s3d.at(channel_cut, x=WALL_THICKNESS + 5.0 + CHANNEL_SEG_LEN / 2.0, z=BLOCK_HEIGHT - CHANNEL_DEPTH - CHAMFER_SIZE)
horizontal = s3d.at(channel_cut, on=s3d.grid(1, 3, 0, -(CHANNEL_WIDTH + CHANNEL_SPACING)).move(y=WALL_THICKNESS + 5.0))
vertical_cut = s3d.extrude("vertical_channel", s3d.rect(CHANNEL_WIDTH, 34.0), CHANNEL_DEPTH + CHAMFER_SIZE)
vertical_cut = s3d.at(vertical_cut, x=WALL_THICKNESS + 5.0, y=-5.0, z=BLOCK_HEIGHT - CHANNEL_DEPTH - CHAMFER_SIZE)
vertical2 = s3d.at(s3d.copy(vertical_cut), x=WALL_THICKNESS + 5.0 + CHANNEL_SEG_LEN)
s3d.cut(base, horizontal, vertical_cut, vertical2)
s3d.hole(base, COUNTERSINK_HOLE_DIAM, on=s3d.Frame((BLOCK_LENGTH / 2.0, 0, BLOCK_HEIGHT / 2.0), normal=(1, 0, 0)), depth=COUNTERSINK_DEPTH, csk=(COUNTERSINK_DIAM, COUNTERSINK_ANGLE))