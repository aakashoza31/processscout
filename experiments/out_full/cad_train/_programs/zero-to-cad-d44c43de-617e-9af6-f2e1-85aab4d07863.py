import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
EDGE_CHAMFER = 1.5
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_MARGIN = 8.0
SLOT_SPACING_X = 10.0
SLOT_SPACING_Y = 10.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.extrude("VentPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
slots = s3d.grid(5, 2, SLOT_WIDTH + SLOT_SPACING_X, SLOT_HEIGHT + SLOT_SPACING_Y).move(x=-2.0, y=-5.0)
slot_tool = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
slot_tools = s3d.at(slot_tool, on=slots)
s3d.cut(plate, slot_tools)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))