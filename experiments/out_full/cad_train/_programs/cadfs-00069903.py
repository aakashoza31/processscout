import sand3d as s3d

PLATE_WIDTH = 80.9
PLATE_HEIGHT = 128.5
PLATE_THICKNESS = 2.0
SLOT_RADIUS = 1.5
SLOT_STRAIGHT_LENGTH = 5.9
SLOT_CENTER_X = 32.0
SLOT_CENTER_Y = 61.3
SLOT_COUNT_X = 2
SLOT_COUNT_Y = 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_STRAIGHT_LENGTH + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), 4)
slot_tools = s3d.at(slot_tool, on=s3d.grid(SLOT_COUNT_X, SLOT_COUNT_Y, 2 * SLOT_CENTER_X, 2 * SLOT_CENTER_Y), z=-1)
s3d.cut(plate, slot_tools)