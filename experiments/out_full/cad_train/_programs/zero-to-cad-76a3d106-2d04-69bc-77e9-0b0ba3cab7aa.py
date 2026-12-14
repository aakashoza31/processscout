import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
HOUSING_HEIGHT = 20.0
WALL_THICKNESS = 3.0
RECESSED_DEPTH = 2.0
RECESSED_OFFSET = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 4
HOLE_COLS = 5
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0

inner_width = OUTER_WIDTH - 2 * RECESSED_OFFSET
inner_depth = OUTER_DEPTH - 2 * RECESSED_OFFSET
rib_count_x = int((inner_width - WALL_THICKNESS) // RIB_SPACING) + 1
rib_count_y = int((inner_depth - WALL_THICKNESS) // RIB_SPACING) + 1
rib_pitch_x = (inner_width - WALL_THICKNESS) / (rib_count_x - 1 if rib_count_x > 1 else 1)
rib_pitch_y = (inner_depth - WALL_THICKNESS) / (rib_count_y - 1 if rib_count_y > 1 else 1)

housing = s3d.extrude("Housing", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, chamfer=CHAMFER_SIZE), HOUSING_HEIGHT)
s3d.pocket(housing, s3d.rect(inner_width, inner_depth), depth=RECESSED_DEPTH, on=housing.face("top"))
s3d.hole(housing, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count_x, rib_count_y, rib_pitch_x, rib_pitch_y), z=-RIB_HEIGHT)
s3d.join(housing, ribs)