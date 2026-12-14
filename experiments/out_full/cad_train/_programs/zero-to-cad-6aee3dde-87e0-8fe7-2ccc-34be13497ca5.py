import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 4.0
CORNER_RADIUS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
EDGE_MARGIN = 10.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 20.0
NUM_COLS = 5
NUM_ROWS = 2
CHAMFER_DIST = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_RADIUS), PLATE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
rib_length = PLATE_LENGTH - 2 * EDGE_MARGIN
rib_cross_length = PLATE_WIDTH - 2 * EDGE_MARGIN
left_rib = s3d.at(s3d.box("LeftRib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-PLATE_WIDTH / 2 + RIB_WIDTH / 2)
right_rib = s3d.at(s3d.box("RightRib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2)
front_rib = s3d.at(s3d.box("FrontRib", rib_cross_length, RIB_WIDTH, RIB_HEIGHT), y=PLATE_LENGTH / 2 - RIB_WIDTH / 2)
back_rib = s3d.at(s3d.box("BackRib", rib_cross_length, RIB_WIDTH, RIB_HEIGHT), y=-PLATE_LENGTH / 2 + RIB_WIDTH / 2)
plate = s3d.join(plate, boss, left_rib, right_rib, front_rib, back_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_COLS, NUM_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))