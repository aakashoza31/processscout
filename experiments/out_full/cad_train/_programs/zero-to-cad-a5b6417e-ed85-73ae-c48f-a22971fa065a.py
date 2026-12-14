import sand3d as s3d
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 40.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 6.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 10.0
NUM_HOLES = 5
CHAMFER_SIZE = 0.5

channel = s3d.box("Channel", OUTER_WIDTH, OUTER_HEIGHT, CHANNEL_LENGTH)
cavity = s3d.at(s3d.box("Channel cavity cutter", OUTER_WIDTH - WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH), x=-WALL_THICKNESS / 2)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.box("Reinforcing rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=OUTER_WIDTH / 2 + RIB_THICKNESS / 2, z=CHANNEL_LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(channel, rib)
hole_frames = [s3d.Frame((0, OUTER_HEIGHT / 2, CHANNEL_LENGTH - i * HOLE_SPACING), normal=(0, 1, 0), up=(0, 0, 1)) for i in range(NUM_HOLES)]
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)