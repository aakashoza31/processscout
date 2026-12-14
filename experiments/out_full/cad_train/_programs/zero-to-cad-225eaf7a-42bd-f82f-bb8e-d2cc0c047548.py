import sand3d as s3d
LENGTH = 80.0
THICKNESS = 4.0
WEB_HEIGHT = 30.0
FLANGE_WIDTH = 15.0
BEND_RADIUS = 2.0
HOLE_DIAM = 5.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 6.0
TAB_LENGTH = 12.0
TAB_THICK = 2.0
OUTER_WIDTH = FLANGE_WIDTH + THICKNESS
OUTER_HEIGHT = WEB_HEIGHT + 2 * THICKNESS
NUM_HOLES = int(LENGTH // HOLE_SPACING)
channel = s3d.at(s3d.box("Channel", OUTER_WIDTH, OUTER_HEIGHT, LENGTH), x=-1)
void = s3d.at(s3d.extrude("InnerVoid", s3d.rect(FLANGE_WIDTH, WEB_HEIGHT, r=BEND_RADIUS), LENGTH), x=THICKNESS + FLANGE_WIDTH / 2 - 1, y=THICKNESS + WEB_HEIGHT / 2)
channel = s3d.cut(channel, void)
s3d.hole(channel, HOLE_DIAM, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING).move(x=OUTER_WIDTH / 2 - 1, z=HOLE_SPACING / 2))
tab = s3d.box("Tab", TAB_THICK, TAB_WIDTH, TAB_LENGTH)
tabs = s3d.at(tab, on=s3d.grid(1, 2, 0, LENGTH / 3).move(x=OUTER_WIDTH / 2 - 0.1, z=LENGTH / 2))
channel = s3d.join(channel, tabs)
s3d.chamfer(channel, CHAMFER_SIZE, edges="side", angle=30)