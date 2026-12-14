import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 12.0
BEARING_DIAMETER = 15.0
BEARING_POCKET_DEPTH = 8.0
VENT_HOLE_DIAMETER = 4.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 12.0
VENT_ROWS = 3
VENT_COLS = 2
CHAMFER_DISTANCE = 0.8

block = s3d.extrude("Block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
s3d.hole(block, BEARING_DIAMETER, depth=BEARING_POCKET_DEPTH, on=block.face("top"))
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(y=0, z=0)
vent_tool = s3d.cylinder("Vent cutter", VENT_HOLE_DIAMETER, BLOCK_WIDTH + 2 * VENT_HOLE_DIAMETER)
vent_tool = s3d.at(vent_tool, rx=90, x=0, y=0, z=0)
vent_frames = [frame.turn(ry=90) for frame in vent_frames]
s3d.cut(block, s3d.at(vent_tool, on=vent_frames))