import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
TAB_LENGTH = 25.0
TAB_WIDTH = 15.0
CHAMFER_SIZE = 1.5
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_DEPTH = 12.0
VENT_L_OFFSET = 8.0
NUM_ROWS = 3
NUM_COLS = 4
HOLE_DIAMETER = 5.0
HOLE_SPACING = 22.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
MARGIN = 10.0

x_shift = TAB_LENGTH / 2
plate = s3d.extrude("Plate", s3d.poly([(-PLATE_WIDTH / 2 - x_shift, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2 - x_shift, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2 + TAB_LENGTH - x_shift, -TAB_WIDTH / 2), (PLATE_WIDTH / 2 + TAB_LENGTH - x_shift, TAB_WIDTH / 2), (PLATE_WIDTH / 2 - x_shift, PLATE_HEIGHT / 2), (-PLATE_WIDTH / 2 - x_shift, PLATE_HEIGHT / 2)]), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)

col_pitch = VENT_SLOT_WIDTH + VENT_L_OFFSET + 4.0
row_pitch = VENT_SLOT_DEPTH + VENT_L_OFFSET + 4.0
start_x = -PLATE_WIDTH / 2 + MARGIN + VENT_SLOT_WIDTH / 2 - x_shift
start_y = -PLATE_HEIGHT / 2 + MARGIN + VENT_SLOT_DEPTH / 2
vent_origin_x = start_x + (NUM_COLS - 1) * col_pitch / 2 + VENT_SLOT_WIDTH / 2
vent_origin_y = start_y + (NUM_ROWS - 1) * row_pitch / 2 + VENT_SLOT_DEPTH / 2
vent_frames = s3d.grid(NUM_COLS, NUM_ROWS, col_pitch, row_pitch).move(x=vent_origin_x, y=vent_origin_y)
first_vents = s3d.at(s3d.extrude("Vent slot", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_DEPTH), PLATE_THICKNESS + 0.02), on=vent_frames, z=-0.01)
second_frames = vent_frames.move(x=VENT_L_OFFSET + VENT_SLOT_WIDTH / 2, y=VENT_SLOT_WIDTH / 2 - VENT_SLOT_DEPTH / 2)
second_vents = s3d.at(s3d.extrude("Vent slot", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_WIDTH), PLATE_THICKNESS + 0.02), on=second_frames, z=-0.01)
s3d.cut(plate, first_vents, second_vents)

hole_x = PLATE_WIDTH / 2 + TAB_LENGTH / 2 - x_shift
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING).move(x=hole_x))

rib_nx = int((PLATE_WIDTH - RIB_SPACING) // RIB_SPACING)
rib_ny = int((PLATE_HEIGHT - RIB_SPACING) // RIB_SPACING)
rib_start_x = -PLATE_WIDTH / 2 + RIB_SPACING / 2 - x_shift
rib_start_y = -PLATE_HEIGHT / 2 + RIB_SPACING / 2
rib_frames = s3d.grid(rib_nx, rib_ny, RIB_SPACING, RIB_SPACING, on=plate.face("bottom")).move(x=rib_start_x, y=rib_start_y)
s3d.pocket(plate, s3d.rect(RIB_THICKNESS, RIB_THICKNESS), depth=RIB_HEIGHT, on=rib_frames)