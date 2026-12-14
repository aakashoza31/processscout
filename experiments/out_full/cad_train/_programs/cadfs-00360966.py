import sand3d as s3d

PLATE_WIDTH = 2 * 338
PLATE_HEIGHT = 2 * 250
PLATE_THICKNESS = 18
EDGE_RECESS_START = 229
EDGE_RECESS_END = 235
EDGE_RECESS_DEPTH = 5
SLOT_CENTER_X = 329
SLOT_WIDTH = 6
SLOT_LENGTH = 25
SLOT_RADIUS = 3
SLOT_DEPTH = 10
SLOT_PITCH = 65
SLOT_COUNT_EACH_SIDE = 7

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
recess = s3d.at(s3d.box("EdgeRecess", PLATE_WIDTH + 2, EDGE_RECESS_END - EDGE_RECESS_START, EDGE_RECESS_DEPTH), y=(EDGE_RECESS_START + EDGE_RECESS_END) / 2, z=PLATE_THICKNESS - EDGE_RECESS_DEPTH)
s3d.cut(plate, recess)

def cut_slots(plate, side):
    tool = s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=SLOT_RADIUS), SLOT_DEPTH + 1)
    tool = s3d.at(tool, x=side * SLOT_CENTER_X, z=PLATE_THICKNESS - SLOT_DEPTH)
    s3d.cut(plate, s3d.at(tool, on=s3d.grid(SLOT_COUNT_EACH_SIDE, 1, 0, SLOT_PITCH)))

cut_slots(plate, -1)
cut_slots(plate, 1)