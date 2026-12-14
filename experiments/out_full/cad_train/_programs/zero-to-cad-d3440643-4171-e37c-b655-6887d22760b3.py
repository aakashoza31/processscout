import sand3d as s3d
CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_WIDTH = 20.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 5.0
HOLE_COUNT = 5
RECT_CUT_WIDTH_FACTOR = 0.3
RECT_CUT_HEIGHT_FACTOR = 0.2
RECT_CUT_OFFSET_FACTOR = 0.6
side_length = ((CHANNEL_WIDTH / 2) ** 2 + CHANNEL_HEIGHT ** 2) ** 0.5
hole_spacing = side_length / (HOLE_COUNT + 1)
rect_cut_width = CHANNEL_WIDTH * RECT_CUT_WIDTH_FACTOR
rect_cut_height = CHANNEL_HEIGHT * RECT_CUT_HEIGHT_FACTOR
rect_cut_offset = CHANNEL_WIDTH * RECT_CUT_OFFSET_FACTOR
rect_cut_left = rect_cut_offset - rect_cut_width / 2
rect_cut_right = rect_cut_offset + rect_cut_width / 2
rect_cut_top = rect_cut_height / 2
outer_profile = s3d.poly([(0.0, 0.0), (rect_cut_left, 0.0), (rect_cut_left, rect_cut_top), (rect_cut_right, rect_cut_top), (rect_cut_right, 0.0), (CHANNEL_WIDTH, 0.0), (CHANNEL_WIDTH / 2, CHANNEL_HEIGHT)], chamfer=CHAMFER_DISTANCE)
inner_profile = s3d.poly([(1.0, 1.0), (rect_cut_left + 1.0, 1.0), (rect_cut_left + 1.0, rect_cut_top + 1.0), (rect_cut_right - 1.0, rect_cut_top + 1.0), (rect_cut_right - 1.0, 1.0), (CHANNEL_WIDTH - 1.0, 1.0), (CHANNEL_WIDTH / 2, CHANNEL_HEIGHT - 1.0)], chamfer=CHAMFER_DISTANCE)
channel = s3d.extrude('Channel', outer_profile, CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude('Interior', inner_profile, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
frames = s3d.ring(HOLE_COUNT, hole_spacing * 2, start=0, angle=0, on=s3d.Frame((CHANNEL_WIDTH / 4, CHANNEL_HEIGHT / 2, CHANNEL_LENGTH / 2), normal=(-CHANNEL_HEIGHT / side_length, (CHANNEL_WIDTH / 2) / side_length, 0), up=(0,0,1)))
s3d.hole(channel, HOLE_DIAMETER, on=frames)
s3d.hole(channel, COUNTERSINK_DIAMETER, depth=3.2, on=frames)