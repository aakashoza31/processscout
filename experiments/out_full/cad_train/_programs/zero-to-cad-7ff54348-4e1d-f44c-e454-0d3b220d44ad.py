import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
EDGE_CHAMFER = 2.0
COOLANT_CHANNEL_WIDTH = 20.0
COOLANT_CHANNEL_DEPTH = 5.0
COOLANT_CHANNEL_SPACING = 30.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
GALLERY_HOLE_DIA = 8.0
GALLERY_ROWS = 3
GALLERY_COLS = 4

plate = s3d.extrude("base_plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
channels = s3d.extrude("coolant_channel", s3d.rect(COOLANT_CHANNEL_WIDTH, PLATE_THICKNESS - 2 * EDGE_CHAMFER), COOLANT_CHANNEL_DEPTH)
channels = s3d.at(channels, x=-COOLANT_CHANNEL_SPACING / 2)
channel_pair = s3d.at(s3d.copy(channels), x=COOLANT_CHANNEL_SPACING)
s3d.cut(plate, channels, channel_pair)

mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))

gallery_x = (PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET - GALLERY_HOLE_DIA) / (GALLERY_COLS - 1)
gallery_y = (PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET - GALLERY_HOLE_DIA) / (GALLERY_ROWS - 1)
gallery_frames = s3d.grid(GALLERY_COLS, GALLERY_ROWS, gallery_x, gallery_y).move(x=-PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET + GALLERY_HOLE_DIA / 2 + (GALLERY_COLS - 1) * gallery_x / 2, y=-PLATE_WIDTH / 2 + MOUNT_HOLE_OFFSET + GALLERY_HOLE_DIA / 2 + (GALLERY_ROWS - 1) * gallery_y / 2)
s3d.hole(plate, GALLERY_HOLE_DIA, on=gallery_frames)