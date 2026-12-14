import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 40.0
BASE_THICKNESS = 5.0
WALL_THICKNESS = 1.0
CHANNEL_LENGTH = 60.0
RIB_HEIGHT = 15.0
RIB_WIDTH = 40.0
RIB_THICKNESS = 2.0
NUM_HOLES = 3
HOLE_DIAMETER = 4.5
HOLE_SPACING = 25.0
CHAMFER_SIZE = 0.3

channel = s3d.extrude("channel bottom", s3d.rect(OVERALL_WIDTH, CHANNEL_LENGTH), BASE_THICKNESS)
channel = s3d.at(channel, y=-CHANNEL_LENGTH / 2 + 15)
left = s3d.at(s3d.box("left wall", WALL_THICKNESS, CHANNEL_LENGTH, OVERALL_HEIGHT), x=-OVERALL_WIDTH / 2 + WALL_THICKNESS / 2, y=-CHANNEL_LENGTH / 2 + 15)
right = s3d.at(s3d.box("right wall", WALL_THICKNESS, CHANNEL_LENGTH, OVERALL_HEIGHT), x=OVERALL_WIDTH / 2 - WALL_THICKNESS / 2, y=-CHANNEL_LENGTH / 2 + 15)
s3d.join(channel, left, right)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, CHANNEL_LENGTH, RIB_HEIGHT), y=15, z=BASE_THICKNESS)
s3d.join(channel, rib)
hole_frames = [s3d.Frame((0, -15, OVERALL_HEIGHT / 2 + i * HOLE_SPACING), normal=(1, 0, 0)) for i in range(NUM_HOLES)]
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames, depth=OVERALL_WIDTH + 2 * WALL_THICKNESS)
s3d.chamfer(channel, CHAMFER_SIZE, angle=1.0)