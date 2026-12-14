import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
EDGE_MARGIN = 8.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 12.0
VENT_ROWS = 3
VENT_COLS = 4
CLEARANCE_HOLE_DIA = 4.0
CLEARANCE_HOLE_OFFSET = 5.0
LIP_THICKNESS = 1.5
LIP_HEIGHT = 2.0
CHAMFER_DISTANCE = 0.5

plate = s3d.box("result", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot_pitch_x = (PLATE_WIDTH - 2 * EDGE_MARGIN) / (VENT_COLS - 1)
slot_pitch_y = (PLATE_HEIGHT - 2 * EDGE_MARGIN) / (VENT_ROWS - 1)
slots = s3d.at(s3d.box("vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, PLATE_THICKNESS), z=0)
s3d.cut(plate, s3d.at(slots, on=s3d.grid(VENT_COLS, VENT_ROWS, slot_pitch_x, slot_pitch_y)))
corner_distance = EDGE_MARGIN - CLEARANCE_HOLE_OFFSET
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=s3d.grid(2, 2, 2 * corner_distance, 2 * corner_distance))
lip = s3d.box("lip", PLATE_WIDTH + 2 * LIP_THICKNESS, PLATE_HEIGHT + 2 * LIP_THICKNESS, LIP_HEIGHT)
s3d.join(plate, lip)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")