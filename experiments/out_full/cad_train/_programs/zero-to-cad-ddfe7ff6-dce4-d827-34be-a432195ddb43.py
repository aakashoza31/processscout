import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
RIM_WIDTH = 10.0
RIM_HEIGHT = 2.5
RIM_BEVEL = 0.5
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 90.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
ROWS = 3
COLS = 3
TAB_LENGTH = 20.0
TAB_DEPTH = 4.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 2.0
POCKET_RADIUS = 15.0
POCKET_DEPTH = 1.5

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS), z=2.0)
rim = s3d.at(s3d.box("rim", PLATE_WIDTH, PLATE_LENGTH, RIM_HEIGHT), z=7.0)
opening = s3d.at(s3d.box("rim opening", PLATE_WIDTH - 2 * RIM_WIDTH, PLATE_LENGTH - 2 * RIM_WIDTH, RIM_HEIGHT + 0.2), z=7.0)
s3d.cut(rim, opening)
s3d.join(plate, rim)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(COLS, ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=7.0), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
tabs = s3d.at(s3d.box("mounting tab", TAB_DEPTH, TAB_LENGTH, PLATE_THICKNESS + RIM_HEIGHT), x=PLATE_WIDTH / 2 + TAB_DEPTH / 2, z=2.0)
other_tab = s3d.transform(s3d.copy(tabs), mirror="x")
s3d.join(plate, tabs, other_tab)
boss = s3d.cylinder("underside boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.join(plate, boss)