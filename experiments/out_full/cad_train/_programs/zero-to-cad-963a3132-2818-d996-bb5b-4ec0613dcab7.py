import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 2.0
CHANNEL_LENGTH = 80.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 20.0
CLEARANCE_HOLE_DIAMETER = 5.5
HOLE_ROWS = 3
HOLE_COLUMNS = 5
CHAMFER_SIZE = 0.5
RIB_OVERLAP = 0.5
SIDE_CUT_EXTRA = 0.5

channel = s3d.box("Channel", OUTER_WIDTH, OUTER_HEIGHT, CHANNEL_LENGTH)
interior = s3d.box("Interior", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS)
s3d.at(interior, z=WALL_THICKNESS)
s3d.cut(channel, interior)
opening_width = WALL_THICKNESS + SIDE_CUT_EXTRA
side_cutter = s3d.box("Side opening cutter", opening_width, OUTER_HEIGHT + WALL_THICKNESS, CHANNEL_LENGTH + WALL_THICKNESS)
s3d.at(side_cutter, x=OUTER_WIDTH / 2 - opening_width / 2, z=-WALL_THICKNESS / 2)
s3d.cut(channel, side_cutter)
rib_center_x = -OUTER_WIDTH / 2 + WALL_THICKNESS - RIB_OVERLAP + RIB_WIDTH / 2
rib_center_y = -OUTER_HEIGHT / 2 + WALL_THICKNESS + (OUTER_HEIGHT - 2 * WALL_THICKNESS - RIB_HEIGHT) / 2 + RIB_HEIGHT / 2
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, CHANNEL_LENGTH)
s3d.at(rib, x=rib_center_x, y=rib_center_y, z=-CHANNEL_LENGTH / 2)
s3d.join(channel, rib)
hole_spacing_z = CHANNEL_LENGTH / (HOLE_COLUMNS + 1)
hole_spacing_y = (OUTER_HEIGHT - 2 * WALL_THICKNESS) / (HOLE_ROWS + 1)
hole_frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, hole_spacing_z, hole_spacing_y).turn(ry=90).move(z=CHANNEL_LENGTH / 2)
s3d.hole(channel, CLEARANCE_HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)
s3d.transform(channel, x=1.25, z=CHANNEL_LENGTH / 2)