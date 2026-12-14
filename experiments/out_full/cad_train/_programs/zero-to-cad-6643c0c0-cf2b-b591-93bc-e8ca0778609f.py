import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 40.0
WALL_THICKNESS = 2.0
WEB_THICKNESS = 3.0
EXTRUDE_LENGTH = 15.0
HOLE_DIAMETER = 4.0
NUM_HOLES = 2
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
inner_height = CHANNEL_HEIGHT - 2 * WALL_THICKNESS
cavity_half_width = (inner_width - WEB_THICKNESS) / 2
left_center_x = -(WEB_THICKNESS / 2 + cavity_half_width / 2)
right_center_x = WEB_THICKNESS / 2 + cavity_half_width / 2

channel = s3d.extrude("Channel", s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), EXTRUDE_LENGTH)
left_cavity = s3d.at(s3d.extrude("left cavity", s3d.rect(cavity_half_width, inner_height), EXTRUDE_LENGTH), x=left_center_x)
right_cavity = s3d.at(s3d.extrude("right cavity", s3d.rect(cavity_half_width, inner_height), EXTRUDE_LENGTH), x=right_center_x)
s3d.cut(channel, left_cavity, right_cavity)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)