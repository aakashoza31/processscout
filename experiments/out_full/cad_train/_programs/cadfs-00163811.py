import sand3d as s3d

OUTER_X = 368.3
OUTER_Y = 361.95
PLATE_THICKNESS = 6.35
OPENING_WIDTH = 63.5
RAIL_WIDTH = 6.35
OPENING_COLUMNS = 5
OPENING_ROWS = 5

plate = s3d.box("Grid plate", OUTER_X, OUTER_Y, PLATE_THICKNESS)
pitch = OPENING_WIDTH + RAIL_WIDTH
openings = s3d.at(s3d.box("opening cutter", OPENING_WIDTH, OPENING_WIDTH, PLATE_THICKNESS * 2), on=s3d.grid(OPENING_COLUMNS, OPENING_ROWS, pitch, pitch), z=-PLATE_THICKNESS / 2)
s3d.cut(plate, openings)
