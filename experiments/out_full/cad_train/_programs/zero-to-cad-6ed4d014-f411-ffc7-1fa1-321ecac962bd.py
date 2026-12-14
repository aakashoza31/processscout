import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 5.0
GRID_ROWS = 4
GRID_COLS = 6
MARGIN_X = 10.0
MARGIN_Y = 10.0
CHAMFER_DISTANCE = 0.5

spacing_x = (PLATE_WIDTH - 2 * MARGIN_X) / (GRID_COLS - 1)
spacing_y = (PLATE_LENGTH - 2 * MARGIN_Y) / (GRID_ROWS - 1)
cutter_depth = PLATE_THICKNESS / 2 + PLATE_THICKNESS
cutter_center_y = PLATE_WIDTH / 2 - (PLATE_THICKNESS / 2) / 2

plate = s3d.extrude("Perforated plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)

def slot_row(side, row):
    z = PLATE_THICKNESS / 2 + (row - (GRID_ROWS - 1) / 2) * spacing_y
    tool = s3d.box("Side slot", SLOT_WIDTH, cutter_depth, SLOT_LENGTH)
    frames = s3d.grid(GRID_COLS, 1, spacing_x).move(y=side * cutter_center_y, z=z - SLOT_LENGTH / 2)
    return s3d.at(tool, on=frames)

tools = [slot_row(side, row) for side in (-1, 1) for row in range(GRID_ROWS)]
s3d.cut(plate, tools)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
