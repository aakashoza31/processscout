import sand3d as s3d

OUTER_WIDTH = 154.178
OUTER_HEIGHT = 74.93
PLATE_THICKNESS = 5.08
RECESS_WIDTH = 149.098
RECESS_HEIGHT = 69.85
RECESS_STEP = 2.54
SLOT_WIDTH = 2.54
SLOT_HEIGHT = 50.8
SLOT_SPACING = 25.4
SLOT_COUNT = 5

plate = s3d.box("Plate", OUTER_WIDTH, OUTER_HEIGHT, PLATE_THICKNESS)
recess = s3d.at(s3d.box("recess tool", RECESS_WIDTH, RECESS_HEIGHT, RECESS_STEP * 2), z=PLATE_THICKNESS - RECESS_STEP)
plate = s3d.cut(plate, recess)
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS + RECESS_STEP)
slots = s3d.at(slot_tool, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING), z=-RECESS_STEP)
plate = s3d.cut(plate, slots)