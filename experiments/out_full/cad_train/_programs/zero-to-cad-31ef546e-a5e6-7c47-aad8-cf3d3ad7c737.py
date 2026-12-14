import sand3d as s3d

SHEET_LENGTH = 80.0
SHEET_WIDTH = 50.0
SHEET_THICKNESS = 2.0
CORNER_RADIUS = 4.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 5.0
SLOT_PITCH_X = 20.0
SLOT_PITCH_Y = 20.0
COL_COUNT = 3
ROW_COUNT = 2
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
MARGIN = 5.0

base = s3d.extrude("Base", s3d.rect(SHEET_LENGTH, SHEET_WIDTH, r=CORNER_RADIUS), SHEET_THICKNESS)
slots = s3d.extrude("Slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SHEET_THICKNESS)
slot_frames = s3d.grid(COL_COUNT, ROW_COUNT, SLOT_PITCH_X, SLOT_PITCH_Y, stagger=True)
s3d.cut(base, s3d.at(slots, on=slot_frames))
rib_length = SHEET_WIDTH - 2 * MARGIN
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), z=SHEET_THICKNESS)
s3d.join(base, rib)
