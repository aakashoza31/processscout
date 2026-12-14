import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_WIDTH = 10.0
WALL_THICKNESS = 1.0
TAB_HEIGHT = 12.0
TAB_EXTENSION = -8.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
HOLE_OFFSET_FROM_START = 10.0

channel = s3d.extrude("Channel", s3d.poly([(-36, -15), (44, -15), (44, 15), (-44, 15), (-44, 3), (-36, 3)]), CHANNEL_WIDTH)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)
cavity = s3d.extrude("UndersideCavity", s3d.poly([(-35, -14), (43, -14), (43, 14), (-43, 14), (-43, 4), (-35, 4)]), CHANNEL_WIDTH - WALL_THICKNESS + 1.5)
cavity = s3d.at(cavity, z=-1.5)
s3d.cut(channel, cavity)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_OFFSET_FROM_START - CHANNEL_LENGTH / 2 + (HOLE_COUNT - 1) * HOLE_SPACING / 2, y=-CHANNEL_WIDTH / 2))