import sand3d as s3d

WIDTH = 90.0
HEIGHT = 60.0
THICKNESS = 4.0
CHAMFER = 2.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_COUNT = 3
SLOT_SPACING = 20.0
SLOT_OFFSET = 10.0
MOUNT_DIAMETER = 4.0
EDGE_MARGIN = 8.0
ROW_SPACING = 30.0
COL_SPACING = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_OFFSET = 0.0

panel = s3d.box("Panel", WIDTH, HEIGHT, THICKNESS)
s3d.chamfer(panel, CHAMFER, edges="bottom")
notch_y = HEIGHT / 2 - TAB_HEIGHT / 2 + TAB_OFFSET
notch = s3d.at(s3d.box("Tab notch", TAB_WIDTH, TAB_HEIGHT, THICKNESS + 2 * CHAMFER), y=notch_y)
s3d.cut(panel, notch)
slots_y = SLOT_OFFSET - HEIGHT / 2
slots = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, THICKNESS + 2 * CHAMFER), on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING), y=slots_y)
s3d.cut(panel, slots)