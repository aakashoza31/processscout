import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 2.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 10
EDGE_CLEARANCE = 10.0
POCKET_DEPTH = 2.0
POCKET_MARGIN = 5.0
CHAMFER_DISTANCE = 0.5
TAB_LENGTH = 10.0
TAB_THICKNESS = FLANGE_THICKNESS
TAB_WIDTH = FLANGE_WIDTH / 2

base = s3d.box("flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS)
rib = s3d.at(s3d.box("rib", FLANGE_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="rib.top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, (FLANGE_LENGTH - 2 * EDGE_CLEARANCE) / (HOLE_COUNT - 1)))
pocket = s3d.at(s3d.box("pocket tool", FLANGE_LENGTH - 2 * POCKET_MARGIN, FLANGE_WIDTH - 2 * POCKET_MARGIN, POCKET_DEPTH + 1), z=-0.5)
s3d.cut(base, pocket)
tabs = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=FLANGE_LENGTH / 2 + TAB_LENGTH / 2)
other_tab = s3d.transform(s3d.copy(tabs), mirror="x")
s3d.join(base, tabs, other_tab)
