import sand3d as s3d

CHANNEL_LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 1.0
END_TAB_THICKNESS = 2.0
END_TAB_WIDTH = 15.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_COUNT = 6
CHAMFER_DISTANCE = 0.2

channel = s3d.box("Channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, CHANNEL_LENGTH)
cavity = s3d.at(s3d.box("Cavity", CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
tab_x = -CHANNEL_WIDTH / 2 + END_TAB_WIDTH / 2
lower_tab = s3d.at(s3d.box("EndTab", END_TAB_WIDTH, CHANNEL_HEIGHT, END_TAB_THICKNESS), x=tab_x)
upper_tab = s3d.at(s3d.copy(lower_tab), z=CHANNEL_LENGTH - END_TAB_THICKNESS)
s3d.join(channel, lower_tab, upper_tab)
hole_plane = s3d.Frame((0, 0, CHANNEL_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=hole_plane)
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, CHAMFER_DISTANCE)