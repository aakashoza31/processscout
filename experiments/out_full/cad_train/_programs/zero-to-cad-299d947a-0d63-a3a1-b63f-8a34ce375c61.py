import sand3d as s3d

CHANNEL_LENGTH = 100.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CORNER_RELIEF = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT = 7
NOTCH_SIZE = 5.0

half_width = CHANNEL_WIDTH / 2
half_height = CHANNEL_HEIGHT / 2
inner_diagonal_offset = WALL_THICKNESS * 2**0.5
cutter_depth = WALL_THICKNESS * 2
hole_spacing = CHANNEL_LENGTH / (HOLE_COUNT + 1)
stagger_offset = CHANNEL_HEIGHT / 4
outer = s3d.poly([(-half_width, -half_height), (half_width, -half_height), (half_width, half_height - NOTCH_SIZE), (half_width - NOTCH_SIZE, half_height), (-half_width + NOTCH_SIZE, half_height), (-half_width, half_height - NOTCH_SIZE)])
inner_right_x = half_width - WALL_THICKNESS
inner_bottom_y = -half_height + WALL_THICKNESS
inner_top_y = half_height - WALL_THICKNESS
inner_diagonal_x = half_width - NOTCH_SIZE - inner_diagonal_offset + WALL_THICKNESS
inner_diagonal_y = half_height - NOTCH_SIZE - inner_diagonal_offset + WALL_THICKNESS
inner = s3d.poly([(inner_right_x, inner_bottom_y), (inner_right_x, inner_diagonal_y), (inner_diagonal_x, inner_top_y), (-inner_diagonal_x, inner_top_y), (-inner_right_x, inner_diagonal_y), (-inner_right_x, inner_bottom_y)])
channel = s3d.extrude("channel", outer, CHANNEL_LENGTH)
cavity = s3d.extrude("cavity", inner, CHANNEL_LENGTH - WALL_THICKNESS + cutter_depth, on=s3d.Frame((0, 0, -cutter_depth)))
s3d.cut(channel, cavity)
hole_frames = [s3d.Frame((half_width, stagger_offset if i % 2 else -stagger_offset, -CHANNEL_LENGTH / 2 + i * hole_spacing), normal=(1, 0, 0), up=(0, 0, 1)) for i in range(1, HOLE_COUNT + 1)]
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, CORNER_RELIEF, angle=60)