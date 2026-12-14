import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 5.0
RIB_LENGTH = PLATE_LENGTH
HOLE_DIAMETER = 6.5
HOLE_SPACING = 40.0
CHAMFER_SIZE = 2.0
TAB_WIDTH = 15.0
TAB_LENGTH = 20.0
REINFORCEMENT_RIB_WIDTH = 10.0
REINFORCEMENT_RIB_HEIGHT = 8.0

base = s3d.box("result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=45)
s3d.hole(base, 24, depth=PLATE_THICKNESS)

side_tabs = s3d.at(s3d.box("side tabs", TAB_WIDTH, TAB_LENGTH, PLATE_THICKNESS), on=[s3d.Frame((PLATE_LENGTH / 2 + TAB_WIDTH / 2, 0, 0)), s3d.Frame((-PLATE_LENGTH / 2 - TAB_WIDTH / 2, 0, 0))])
end_tabs = s3d.at(s3d.box("end tabs", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), on=[s3d.Frame((0, PLATE_WIDTH / 2 + TAB_WIDTH / 2, 0)), s3d.Frame((0, -PLATE_WIDTH / 2 - TAB_WIDTH / 2, 0))])
s3d.join(base, side_tabs, end_tabs)

rib = s3d.at(s3d.box("central rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=PLATE_THICKNESS)
s3d.join(base, rib)

bottom_a = s3d.at(s3d.box("bottom rib a", PLATE_LENGTH, REINFORCEMENT_RIB_WIDTH, REINFORCEMENT_RIB_HEIGHT), z=-REINFORCEMENT_RIB_HEIGHT)
bottom_b = s3d.at(s3d.box("bottom rib b", REINFORCEMENT_RIB_WIDTH, PLATE_WIDTH, REINFORCEMENT_RIB_HEIGHT), z=-REINFORCEMENT_RIB_HEIGHT)
s3d.join(base, bottom_a, bottom_b)

s3d.hole(base, HOLE_DIAMETER, depth=PLATE_THICKNESS + REINFORCEMENT_RIB_HEIGHT + RIB_THICKNESS + 2 * CHAMFER_SIZE, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))