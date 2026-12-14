import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
TAB_WIDTH = 30.0
TAB_LENGTH = 15.0
TAB_HEIGHT = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_ROWS = 4
HOLE_COLS = 5
CHAMFER_SIZE = 1.0
INNER_CAVITY_MARGIN = 4.0

inner_width = PLATE_WIDTH - 2 * INNER_CAVITY_MARGIN
inner_length = PLATE_LENGTH - 2 * INNER_CAVITY_MARGIN
cavity_depth = PLATE_THICKNESS - WALL_THICKNESS
cavity_floor_height = PLATE_THICKNESS + TAB_HEIGHT - cavity_depth
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(inner_width, inner_length), depth=PLATE_THICKNESS - cavity_floor_height, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))