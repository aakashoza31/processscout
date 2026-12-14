import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_MARGIN_X = 20.0
HOLE_MARGIN_Y = 15.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0

INNER_LENGTH = BASE_LENGTH - 2 * RIB_OFFSET
INNER_WIDTH = BASE_WIDTH - 2 * RIB_OFFSET
TOTAL_HEIGHT = BASE_THICKNESS + RIB_HEIGHT
SLOT_DEPTH = RIB_OFFSET + CHAMFER_SIZE

base = s3d.extrude("BaseAndRib", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), TOTAL_HEIGHT)
s3d.pocket(base, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=RIB_HEIGHT)

slot_x = BASE_LENGTH / 2 - RIB_OFFSET / 2
slot_y = BASE_WIDTH / 2 - RIB_OFFSET / 2
slot_height = RIB_HEIGHT + CHAMFER_SIZE + BASE_THICKNESS
slot_x_tool = s3d.box("slot x", SLOT_DEPTH, SLOT_LENGTH, slot_height)
slot_y_tool = s3d.box("slot y", SLOT_LENGTH, SLOT_DEPTH, slot_height)
s3d.cut(base,
    s3d.at(slot_x_tool, x=slot_x, z=BASE_THICKNESS),
    s3d.at(s3d.copy(slot_x_tool), x=-slot_x, z=BASE_THICKNESS),
    s3d.at(slot_y_tool, x=0, y=slot_y, z=BASE_THICKNESS),
    s3d.at(s3d.copy(slot_y_tool), x=0, y=-slot_y, z=BASE_THICKNESS))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))