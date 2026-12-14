import sand3d as s3d

COVER_WIDTH = 80.0
COVER_DEPTH = 60.0
COVER_THICKNESS = 5.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 10.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 4
HOLE_COLS = 5
STAGGER_OFFSET = 5.0
REINFORCEMENT_RIB_WIDTH = 1.5
REINFORCEMENT_RIB_HEIGHT = COVER_THICKNESS / 2.0
REINFORCEMENT_RIB_COUNT = 3

rib_width = COVER_WIDTH - 2 * RIB_OFFSET
rib_depth = COVER_DEPTH - 2 * RIB_OFFSET
reinforcement_rib_depth = COVER_DEPTH - 6.0

part = s3d.box("cover", COVER_WIDTH, COVER_DEPTH, COVER_THICKNESS)
rear_rib = s3d.at(s3d.box("rear rib", rib_width, rib_depth, RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(part, rear_rib)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, stagger=True).move(x=-COVER_WIDTH / 2.0 + HOLE_SPACING_X / 2.0, y=-COVER_DEPTH / 2.0 + HOLE_SPACING_Y / 2.0))
reinforcement = s3d.at(s3d.box("reinforcement rib", REINFORCEMENT_RIB_WIDTH, reinforcement_rib_depth, REINFORCEMENT_RIB_HEIGHT), z=COVER_THICKNESS)
reinforcement = s3d.at(reinforcement, on=s3d.grid(REINFORCEMENT_RIB_COUNT, 1, COVER_WIDTH / (REINFORCEMENT_RIB_COUNT + 1)))
s3d.join(part, reinforcement)