import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 30.0
THICKNESS = 10.0
TAB_WIDTH = 20.0
TAB_LENGTH = 30.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 4.5
HOLE_COUNT = 5
HOLE_SPACING = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0
POCKET_MARGIN = 2.0
POCKET_DEPTH = 6.0
RIB_CUT_DEPTH = 2.0
TAB_POCKET_CUT_DEPTH = THICKNESS - 2.0

outline = s3d.poly([(-BASE_WIDTH / 2, -BASE_HEIGHT / 2), (BASE_WIDTH / 2, -BASE_HEIGHT / 2), (BASE_WIDTH / 2, BASE_HEIGHT / 2), (TAB_WIDTH / 2, BASE_HEIGHT / 2), (TAB_WIDTH / 2, BASE_HEIGHT / 2 + TAB_LENGTH), (-TAB_WIDTH / 2, BASE_HEIGHT / 2 + TAB_LENGTH), (-TAB_WIDTH / 2, BASE_HEIGHT / 2), (-BASE_WIDTH / 2, BASE_HEIGHT / 2)])
bracket = s3d.extrude("Bracket", outline, THICKNESS)
s3d.chamfer(bracket, CHAMFER_DIST, edges="top")
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).move(y=BASE_HEIGHT / 2 + HOLE_SPACING / 2))
rib_positions = s3d.grid(5, 1, RIB_SPACING).move(y=-BASE_HEIGHT / 2 + RIB_HEIGHT / 2)
rib_tool = s3d.box("Rib recess tool", RIB_WIDTH, RIB_HEIGHT, RIB_CUT_DEPTH)
s3d.cut(bracket, *s3d.at(rib_tool, on=rib_positions))
pocket = s3d.at(s3d.box("Tab pocket tool", TAB_WIDTH - 2 * POCKET_MARGIN, POCKET_DEPTH, TAB_POCKET_CUT_DEPTH), y=BASE_HEIGHT / 2 + TAB_LENGTH / 2)
s3d.cut(bracket, pocket)