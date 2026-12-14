import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
BASE_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
INNER_LENGTH = PLATE_LENGTH - 2 * RIB_WIDTH
INNER_WIDTH = PLATE_WIDTH - 2 * RIB_WIDTH
SLOT_WIDTH = 3.0
SLOT_LENGTH = INNER_LENGTH * 0.7
SLOT_ANGLE = 45.0
SLOT_OFFSET = (INNER_LENGTH - SLOT_LENGTH) / 2 * 0.5
TOTAL_THICKNESS = BASE_THICKNESS + RIB_HEIGHT
CHAMFER_SIZE = 0.8

plate = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, TOTAL_THICKNESS)
s3d.pocket(plate, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=RIB_HEIGHT, on=plate.face("top"))
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), TOTAL_THICKNESS)
slots = s3d.at(slots, z=0, rz=SLOT_ANGLE)
slot_a = s3d.at(s3d.copy(slots), x=0, y=0)
slot_b = s3d.at(s3d.copy(slots), x=-SLOT_OFFSET, y=SLOT_OFFSET)
slot_c = s3d.at(slots, x=SLOT_OFFSET, y=-SLOT_OFFSET)
s3d.cut(plate, slot_a, slot_b, slot_c)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")