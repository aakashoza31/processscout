import sand3d as s3d

COLUMN_HEIGHT = 80.0
OUTER_WIDTH = 30.0
OUTER_DEPTH = 30.0
WALL_THICKNESS = 3.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 12.0
NOTCH_DEPTH = 5.0
CIRCULAR_CUT_RADIUS = 5.0
CIRCULAR_CUT_OFFSET = 10.0
BASE_FILLET_RADIUS = 1.5
RIB_THICKNESS = 5.0
RIB_HEIGHT = 40.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 3
HOLE_COLUMNS = 2
HOLE_SPACING_X = 15.0
HOLE_SPACING_Z = 20.0
CLEARANCE = 0.5

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS - 2 * CLEARANCE
inner_depth = OUTER_DEPTH - 2 * WALL_THICKNESS - 2 * CLEARANCE
body = s3d.box("StructuralColumn", OUTER_WIDTH, OUTER_DEPTH, COLUMN_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_width, inner_depth, COLUMN_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), y=OUTER_DEPTH / 2 - NOTCH_DEPTH / 2, z=COLUMN_HEIGHT / 2 + OUTER_DEPTH / 2 - NOTCH_DEPTH / 2)
s3d.cut(body, notch)
circular = s3d.at(s3d.cylinder("circular cut", 2 * CIRCULAR_CUT_RADIUS, 2 * WALL_THICKNESS), x=0, y=-OUTER_DEPTH / 2 + WALL_THICKNESS, z=COLUMN_HEIGHT / 2 - CIRCULAR_CUT_OFFSET, rx=90)
s3d.cut(body, circular)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, inner_depth, RIB_HEIGHT), x=-inner_width / 2 + RIB_SPACING / 2, y=WALL_THICKNESS + CLEARANCE, z=0)
ribs2 = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(body, ribs, ribs2)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Z).move(x=OUTER_WIDTH / 2 - WALL_THICKNESS / 2, z=COLUMN_HEIGHT / 2 - (HOLE_ROWS - 1) * HOLE_SPACING_Z / 2), depth=OUTER_WIDTH + 2 * WALL_THICKNESS)
