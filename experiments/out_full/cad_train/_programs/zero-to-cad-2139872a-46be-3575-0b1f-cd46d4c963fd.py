import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
RIB_SPACING_X = 20.0
RIB_SPACING_Y = 15.0
HOLE_DIAMETER = 4.0
HOLE_GRID_SPACING_X = 30.0
HOLE_GRID_SPACING_Y = 20.0
CHAMFER_SIZE = 0.5

INNER_LENGTH = BASE_LENGTH - 2 * FRAME_WIDTH
INNER_WIDTH = BASE_WIDTH - 2 * FRAME_WIDTH
RIB_COUNT_X = int(INNER_LENGTH / RIB_SPACING_X) + 1
RIB_COUNT_Y = int(INNER_WIDTH / RIB_SPACING_Y) + 1
CUT_DEPTH = BASE_THICKNESS + FRAME_HEIGHT + RIB_HEIGHT

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
long_rail = s3d.at(s3d.extrude("long rail", s3d.rect(BASE_LENGTH, FRAME_WIDTH), FRAME_HEIGHT), y=BASE_WIDTH / 2 - FRAME_WIDTH / 2, z=BASE_THICKNESS)
long_rail_other = s3d.at(s3d.copy(long_rail), y=-(BASE_WIDTH / 2 - FRAME_WIDTH / 2))
short_rail = s3d.at(s3d.extrude("short rail", s3d.rect(FRAME_WIDTH, INNER_WIDTH), FRAME_HEIGHT), x=BASE_LENGTH / 2 - FRAME_WIDTH / 2, z=BASE_THICKNESS)
short_rail_other = s3d.at(s3d.copy(short_rail), x=-(BASE_LENGTH / 2 - FRAME_WIDTH / 2))
s3d.join(base, long_rail, long_rail_other, short_rail, short_rail_other)

ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT_X, RIB_COUNT_Y, RIB_SPACING_X, RIB_SPACING_Y), z=-RIB_HEIGHT)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_GRID_SPACING_X, HOLE_GRID_SPACING_Y), depth=CUT_DEPTH + RIB_HEIGHT)
