import sand3d as s3d

CHANNEL_HEIGHT = 80.0
CHANNEL_WIDTH = 50.0
WALL_THICKNESS = 2.0
LIP_WIDTH = 10.0
EXTRUDE_LENGTH = 80.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
HOLE_SPACING = EXTRUDE_LENGTH / (HOLE_COUNT + 1)
CHAMFER_DISTANCE = 0.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = WALL_THICKNESS
TOTAL_WIDTH = CHANNEL_WIDTH + 2 * WALL_THICKNESS
TOTAL_HEIGHT = CHANNEL_HEIGHT + LIP_WIDTH

channel = s3d.box("channel", TOTAL_WIDTH, EXTRUDE_LENGTH, TOTAL_HEIGHT)
s3d.chamfer(channel, CHAMFER_DISTANCE, angle=1.0)
void = s3d.box("inner void", CHANNEL_WIDTH, EXTRUDE_LENGTH + 2 * WALL_THICKNESS, CHANNEL_HEIGHT)
void = s3d.at(void, x=WALL_THICKNESS, z=(TOTAL_HEIGHT - CHANNEL_HEIGHT) / 2)
s3d.cut(channel, void)
pocket_tool = s3d.box("clearance pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + WALL_THICKNESS)
pocket_tool = s3d.at(pocket_tool, z=0)
s3d.cut(channel, pocket_tool)
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=s3d.Frame(origin=(-TOTAL_WIDTH / 2, 0, TOTAL_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)