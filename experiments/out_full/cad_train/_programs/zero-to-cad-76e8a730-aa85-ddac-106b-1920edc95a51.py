import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
FLANGE_WIDTH = 10.0
FLANGE_HEIGHT = 3.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 4.0
VENT_SLOT_LENGTH = 12.0
VENT_SLOT_WIDTH = 4.0
VENT_ROWS = 3
VENT_COLS = 4
VENT_MARGIN = 8.0
CHAMFER_SIZE = 0.5

body = s3d.box("Body", PLATE_LENGTH + 2 * FLANGE_WIDTH, PLATE_WIDTH + 2 * FLANGE_WIDTH, PLATE_THICKNESS + FLANGE_HEIGHT)
s3d.cut(body, s3d.at(s3d.box("Flange cavity", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=0))
plate = s3d.box("Base plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.join(body, plate)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(body, rib)
vent_x_spacing = (PLATE_LENGTH - 2 * VENT_MARGIN - VENT_SLOT_LENGTH) / (VENT_COLS - 1)
vent_y_spacing = (PLATE_WIDTH - 2 * VENT_MARGIN - VENT_SLOT_WIDTH) / (VENT_ROWS - 1)
vents = s3d.grid(VENT_COLS, VENT_ROWS, vent_x_spacing, vent_y_spacing)
vent_tool = s3d.at(s3d.box("Vent cutter", VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, PLATE_THICKNESS + 0.1), z=0)
s3d.cut(body, s3d.at(vent_tool, on=vents))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")