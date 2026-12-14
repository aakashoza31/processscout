import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BASE_THICKNESS = 3.0
LID_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 6.0
SNAP_TAB_HEIGHT = 4.0
SNAP_TAB_THICKNESS = 1.0
CHAMFER_SIZE = 0.5

case = s3d.box("parametric_case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT + LID_THICKNESS)
s3d.pocket(case, s3d.rect(CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS), depth=CASE_HEIGHT)
s3d.chamfer(case, CHAMFER_SIZE, edges="all", angle=45)

rib_count_x = int((CASE_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
rib_count_y = int((CASE_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING)
rib_bottom = BASE_THICKNESS - WALL_THICKNESS / 10
rib_depth = RIB_HEIGHT + WALL_THICKNESS / 10
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, rib_depth), z=rib_bottom)
ribs = s3d.at(rib, on=s3d.grid(rib_count_x, rib_count_y, RIB_SPACING, RIB_SPACING))
s3d.join(case, ribs)

tab_bottom = CASE_HEIGHT - WALL_THICKNESS - SNAP_TAB_HEIGHT
snap_tab = s3d.at(s3d.box("snap_tab", CASE_LENGTH - 2 * WALL_THICKNESS + WALL_THICKNESS / 10, SNAP_TAB_THICKNESS, SNAP_TAB_HEIGHT), z=tab_bottom)
s3d.join(case, snap_tab)