import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 30.0
CHANNEL_THICKNESS = 6.0
WALL_THICKNESS = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 12.0
CHAMFER_DISTANCE = 0.5
TAB_LENGTH = 12.0
TAB_WIDTH = 10.0
GUSSET_HEIGHT = 2.0

body = s3d.at(s3d.extrude("body", s3d.rect(CHANNEL_LENGTH, CHANNEL_WIDTH), CHANNEL_THICKNESS), x=-3, z=2)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
cavity = s3d.at(s3d.box("cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_THICKNESS - 2 * WALL_THICKNESS), x=-3, z=3)
s3d.cut(body, cavity)
gusset = s3d.at(s3d.box("gusset", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, GUSSET_HEIGHT), x=-3, z=0)
s3d.join(body, gusset)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, WALL_THICKNESS), x=37, z=2)
s3d.join(body, tab)
s3d.hole(body, HOLE_DIAMETER, depth=CHANNEL_THICKNESS + 2 * WALL_THICKNESS, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-3, z=8))