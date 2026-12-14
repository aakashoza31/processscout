import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 25.0
CHAMFER_DISTANCE = 1.5
TAB_THICKNESS = 4.0
TAB_LENGTH = 20.0
TAB_HEIGHT = 10.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 45.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 5.0

base = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
rib = s3d.at(s3d.box("Rib", BLOCK_LENGTH - 2 * RIB_WIDTH, RIB_WIDTH, RIB_THICKNESS), z=BLOCK_HEIGHT)
s3d.join(base, rib)
tab_center_z = BLOCK_HEIGHT - TAB_HEIGHT / 2
tabs = s3d.at(s3d.box("Tab", TAB_LENGTH, TAB_THICKNESS, TAB_HEIGHT), y=BLOCK_WIDTH / 2 + TAB_THICKNESS / 2, z=tab_center_z - TAB_HEIGHT / 2)
tab_other = s3d.transform(s3d.copy(tabs), mirror="y")
s3d.join(base, tabs, tab_other)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-(HOLE_COLS - 1) * HOLE_SPACING_X, y=-(HOLE_ROWS - 1) * HOLE_SPACING_Y / 2))
s3d.hole(base, COUNTERSINK_DIAMETER, on=[s3d.Frame((0, BLOCK_WIDTH / 2 + TAB_THICKNESS / 2, tab_center_z), normal=(0, 1, 0)), s3d.Frame((0, -BLOCK_WIDTH / 2 - TAB_THICKNESS / 2, tab_center_z), normal=(0, -1, 0))])
pocket = s3d.at(s3d.box("Pocket", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH + CHAMFER_DISTANCE + 1), y=-(BLOCK_WIDTH / 2 - POCKET_WIDTH / 2 - 5), z=BLOCK_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)