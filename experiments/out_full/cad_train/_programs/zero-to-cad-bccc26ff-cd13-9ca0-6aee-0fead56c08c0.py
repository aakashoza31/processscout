import sand3d as s3d

DEVICE_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 2.5
FILLET_RADIUS = 1.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
HOLE_COLS = 3

inner_length = DEVICE_LENGTH - 2 * WALL_THICKNESS
inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
num_ribs = int(inner_length // RIB_SPACING)

channel = s3d.box("channel", DEVICE_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
channel = s3d.fillet(channel, FILLET_RADIUS, edges="side")
interior = s3d.at(s3d.box("interior", inner_length, inner_width, CHANNEL_HEIGHT), z=WALL_THICKNESS)
s3d.cut(channel, interior)
rib = s3d.box("rib", RIB_WIDTH, inner_width, RIB_HEIGHT)
rib_frames = s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-DEVICE_LENGTH / 2 + WALL_THICKNESS + RIB_WIDTH / 2 + (num_ribs - 1) * RIB_SPACING / 2)
ribs = s3d.at(rib, on=rib_frames)
s3d.join(channel, ribs)
end_face = s3d.Frame((DEVICE_LENGTH / 2 - WALL_THICKNESS / 2, 0, CHANNEL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING, on=end_face))