import sand3d as s3d

BLOCK_LENGTH = 100.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
CHANNEL_OUTER_WIDTH = 48.0
CHANNEL_OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.8
SCREW_DIAMETER = 3.0
SCREW_HEAD_DIAMETER = 5.5
SCREW_HEAD_DEPTH = 1.5
HOLE_MARGIN = 10.0
NUM_HOLE_ROWS = 2
NUM_HOLE_COLS = 3

base = s3d.at(s3d.box("Result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), z=-BLOCK_HEIGHT / 2)
channel_frame = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
outer_profile = s3d.poly([(-24, -10), (24, -10), (24, 5), (19, 10), (-24, 10)])
inner_profile = s3d.poly([(-23, -9), (23, -9), (23, 4.59), (18.59, 9), (-23, 9)])
outer = s3d.extrude("Channel", outer_profile, BLOCK_LENGTH, on=channel_frame)
inner = s3d.extrude("ChannelCore", inner_profile, BLOCK_LENGTH - 2 * WALL_THICKNESS, on=channel_frame.move(x=WALL_THICKNESS))
s3d.cut(outer, inner)
hole_frames = [s3d.Frame((x, 24, z), normal=(0, 1, 0), up=(0, 0, 1)) for x in (0, 40) for z in (-5, 5)]
s3d.hole(outer, SCREW_DIAMETER, depth=2 * WALL_THICKNESS, on=hole_frames)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
s3d.cut(base, outer)