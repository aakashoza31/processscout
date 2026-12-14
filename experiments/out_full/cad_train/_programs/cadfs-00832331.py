import sand3d as s3d

PLATE_WIDTH = 238.76
PLATE_HEIGHT = 127.0
PLATE_THICKNESS = 3.175
SLOT_WIDTH = 2.54
SLOT_HEIGHT = 15.24
COLUMN_PITCH = 7.62
ROW_PITCH = 17.78
SLOT_COLUMNS = 6
SLOT_ROWS = 7

plate = s3d.box("Perforated plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, PLATE_THICKNESS * 2)
left_slots = s3d.at(s3d.copy(slot), on=s3d.grid(SLOT_COLUMNS, SLOT_ROWS, COLUMN_PITCH, ROW_PITCH).move(x=-59.17, y=0.4572))
right_slots = s3d.at(slot, on=s3d.grid(SLOT_COLUMNS, SLOT_ROWS, COLUMN_PITCH, ROW_PITCH).move(x=59.17, y=0.4572))
s3d.cut(plate, left_slots, right_slots)