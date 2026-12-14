import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 8.0
BORDER_FILLET = 2.0
BUTTON_DIAMETER = 6.0
BUTTON_DEPTH = 2.0
BUTTON_ROWS = 3
BUTTON_COLS = 4
BUTTON_SPACING_X = 15.0
BUTTON_SPACING_Y = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_Y = 10.0
SLOT_SPACING_X = 30.0
SLOT_ROWS = 2
SLOT_COLS = 3

panel = s3d.extrude("KeypadPanel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=BORDER_FILLET), PANEL_THICKNESS)
slots = s3d.grid(SLOT_COLS, SLOT_ROWS, SLOT_SPACING_X, SLOT_OFFSET_Y * 2)
slot_tool = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PANEL_THICKNESS + 0.01)
slot_tool = s3d.at(slot_tool, z=0)
slot_tool = s3d.at(slot_tool, on=slots, z=-0.005)
panel = s3d.cut(panel, slot_tool)
buttons = s3d.grid(BUTTON_COLS, BUTTON_ROWS, BUTTON_SPACING_X, BUTTON_SPACING_Y)
panel = s3d.hole(panel, BUTTON_DIAMETER, depth=BUTTON_DEPTH, on=buttons.move(z=PANEL_THICKNESS))