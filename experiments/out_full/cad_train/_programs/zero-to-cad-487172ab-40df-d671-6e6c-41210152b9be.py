import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 60.0
CHANNEL_DEPTH = 50.0
WALL_THICKNESS = 1.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 4.0
HOLE_COUNT_PER_SIDE = 3
HOLE_SPACING_FACTOR = 0.2

outer_width = CHANNEL_WIDTH + 2 * WALL_THICKNESS
outer_height = CHANNEL_HEIGHT + WALL_THICKNESS
start_z = CHANNEL_DEPTH * HOLE_SPACING_FACTOR
spacing_z = (CHANNEL_DEPTH - 2 * start_z) / (HOLE_COUNT_PER_SIDE - 1)
channel = s3d.box("Channel", outer_width, outer_height, CHANNEL_DEPTH)
inner = s3d.box("Interior cutter", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_DEPTH + 2 * WALL_THICKNESS)
inner = s3d.at(inner, y=WALL_THICKNESS / 2, z=-WALL_THICKNESS)
s3d.cut(channel, inner)
side_frames = [s3d.Frame((x, outer_height / 2, start_z + i * spacing_z), normal=(1, 0, 0), up=(0, 0, 1)) for x in (-CHANNEL_WIDTH / 2 - WALL_THICKNESS / 2, CHANNEL_WIDTH / 2 + WALL_THICKNESS / 2) for i in range(HOLE_COUNT_PER_SIDE)]
s3d.hole(channel, HOLE_DIAMETER, on=side_frames)