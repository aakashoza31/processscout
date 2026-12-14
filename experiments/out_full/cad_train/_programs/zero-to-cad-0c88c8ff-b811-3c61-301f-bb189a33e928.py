import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
BEVEL_DISTANCE = 0.2
OVAL_WIDTH = 6.0
OVAL_HEIGHT = 4.0
GRID_SPACING_X = 10.0
GRID_SPACING_Y = 10.0
NUM_COLS = 6
NUM_ROWS = 4
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = COVER_THICKNESS

plate = s3d.box("Cover", COVER_WIDTH, COVER_HEIGHT, COVER_THICKNESS)
rib_length = COVER_HEIGHT - 2 * RIB_SPACING
rib_count = int(COVER_WIDTH // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=COVER_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, OVAL_WIDTH, depth=COVER_THICKNESS / 2, on=s3d.grid(NUM_COLS, NUM_ROWS, GRID_SPACING_X, GRID_SPACING_Y))
s3d.hole(plate, OVAL_WIDTH, depth=COVER_THICKNESS / 2, on=s3d.grid(NUM_COLS, NUM_ROWS, GRID_SPACING_X, GRID_SPACING_Y).move(x=GRID_SPACING_X / 2, y=GRID_SPACING_Y / 2))
tab_x = s3d.at(s3d.box("X tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=COVER_WIDTH / 2 + TAB_THICKNESS / 2, z=(COVER_THICKNESS - TAB_HEIGHT) / 2)
tab_x_neg = s3d.transform(s3d.copy(tab_x), mirror="x")
tab_y = s3d.at(s3d.box("Y tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), y=COVER_HEIGHT / 2 + TAB_THICKNESS / 2, z=(COVER_THICKNESS - TAB_HEIGHT) / 2)
tab_y_neg = s3d.transform(s3d.copy(tab_y), mirror="y")
s3d.join(plate, tab_x, tab_x_neg, tab_y, tab_y_neg)
