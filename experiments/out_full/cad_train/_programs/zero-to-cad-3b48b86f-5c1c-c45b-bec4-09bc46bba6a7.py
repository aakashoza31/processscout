import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_WIDTH = 20.0
WALL_THICKNESS = 1.0
NOTCH_WIDTH = 6.0
NOTCH_HEIGHT = 12.0
NOTCH_OFFSET_FROM_BOTTOM = 8.0
SCREW_HOLE_DIAMETER = 3.5
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
SCREW_SPACING = 15.0

channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_HEIGHT, CHANNEL_WIDTH)
cavity = s3d.at(s3d.box("Cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
notch_y = -CHANNEL_HEIGHT / 2 + NOTCH_OFFSET_FROM_BOTTOM + NOTCH_HEIGHT / 2
notch = s3d.at(s3d.box("Notch", WALL_THICKNESS * 0.8, NOTCH_HEIGHT, NOTCH_WIDTH), x=CHANNEL_LENGTH / 2 - WALL_THICKNESS * 0.4, y=notch_y, z=CHANNEL_WIDTH / 2)
s3d.cut(channel, notch)
# The hand-written source points mostly lie outside each end face; these are its intersecting points.
end_y_left = -CHANNEL_HEIGHT / 2 + (-CHANNEL_LENGTH / 2 + WALL_THICKNESS + SCREW_SPACING / 2 + 4 * SCREW_SPACING)
end_y_right = -CHANNEL_HEIGHT / 2 + (-CHANNEL_LENGTH / 2 + WALL_THICKNESS + SCREW_SPACING + 4 * SCREW_SPACING)
left = s3d.at(s3d.cylinder("Left screw tool", SCREW_HOLE_DIAMETER, 2 * WALL_THICKNESS), x=-CHANNEL_LENGTH / 2 + WALL_THICKNESS, y=end_y_left, z=CHANNEL_WIDTH / 2, ry=90)
left_bore = s3d.at(s3d.cylinder("Left counterbore tool", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), x=-CHANNEL_LENGTH / 2 + COUNTERBORE_DEPTH / 2, y=end_y_left, z=CHANNEL_WIDTH / 2, ry=90)
right = s3d.at(s3d.cylinder("Right screw tool", SCREW_HOLE_DIAMETER, 2 * WALL_THICKNESS), x=CHANNEL_LENGTH / 2 - WALL_THICKNESS, y=end_y_right, z=CHANNEL_WIDTH / 2, ry=90)
right_bore = s3d.at(s3d.cylinder("Right counterbore tool", COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), x=CHANNEL_LENGTH / 2 - COUNTERBORE_DEPTH / 2, y=end_y_right, z=CHANNEL_WIDTH / 2, ry=90)
s3d.cut(channel, left, left_bore, right, right_bore)