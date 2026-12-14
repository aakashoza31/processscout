import sand3d as s3d
JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 12.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 8.0
EDGE_CLEARANCE = 5.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 8.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0

pocket_center_y = JAW_WIDTH / 2 - EDGE_CLEARANCE - POCKET_WIDTH / 2
rib_span = JAW_LENGTH - 2 * EDGE_CLEARANCE
jaw = s3d.box("Jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
rib = s3d.box("Rib", RIB_THICKNESS, rib_span, RIB_HEIGHT)
ribs = s3d.at(rib, x=JAW_LENGTH / 2 + RIB_THICKNESS / 2, z=JAW_THICKNESS / 2)
other_rib = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(jaw, ribs, other_rib)
pocket = s3d.box("Pocket tool", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH)
pocket = s3d.at(pocket, y=pocket_center_y, z=JAW_THICKNESS - POCKET_DEPTH)
s3d.cut(jaw, pocket)
s3d.hole(jaw, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=pocket_center_y))
s3d.chamfer(jaw, 0.4, edges="all", angle=30)
