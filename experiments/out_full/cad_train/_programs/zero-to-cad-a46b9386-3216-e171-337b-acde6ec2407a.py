import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
MARGIN = 5.0
CHANNEL_WIDTH = 8.0
CHANNEL_TURNS = 4
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
FILL_HOLE_DIAMETER = 8.0

SEGMENT_HEIGHT = (PLATE_WIDTH - 2 * MARGIN - CHANNEL_WIDTH) / CHANNEL_TURNS
CUT_DEPTH = 2 * PLATE_THICKNESS
X_LEFT = -PLATE_LENGTH / 2 + MARGIN
X_RIGHT = PLATE_LENGTH / 2 - MARGIN
Y_BOTTOM = -PLATE_WIDTH / 2 + MARGIN

plate = s3d.box("baffle", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)

# The four vertical runs and their connecting horizontal runs form the serpentine channel.
for i in range(CHANNEL_TURNS):
    x_center = X_LEFT + CHANNEL_WIDTH / 2 if i % 2 == 0 else X_RIGHT - CHANNEL_WIDTH / 2
    y_center = Y_BOTTOM + SEGMENT_HEIGHT / 2 + i * SEGMENT_HEIGHT
    vertical = s3d.at(s3d.box("vertical channel", CHANNEL_WIDTH, SEGMENT_HEIGHT, CUT_DEPTH), x=x_center, y=y_center, z=-PLATE_THICKNESS / 2)
    horizontal_y = Y_BOTTOM + SEGMENT_HEIGHT + i * SEGMENT_HEIGHT + CHANNEL_WIDTH / 2
    horizontal_length = PLATE_LENGTH - 2 * MARGIN - CHANNEL_WIDTH
    horizontal = s3d.at(s3d.box("horizontal channel", horizontal_length, CHANNEL_WIDTH, CUT_DEPTH), y=horizontal_y, z=-PLATE_THICKNESS / 2)
    s3d.cut(plate, vertical, horizontal)

x_center = X_LEFT + CHANNEL_WIDTH / 2
y_center = Y_BOTTOM + SEGMENT_HEIGHT / 2 + CHANNEL_TURNS * SEGMENT_HEIGHT
final_vertical = s3d.at(s3d.box("final channel", CHANNEL_WIDTH, SEGMENT_HEIGHT, CUT_DEPTH), x=x_center, y=y_center, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, final_vertical)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=25)

px = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
py = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(px, py), (-px, py), (-px, -py), (px, -py)])
s3d.hole(plate, FILL_HOLE_DIAMETER, on=s3d.Frame((0, 0, PLATE_THICKNESS / 2), normal=(0, 1, 0)))