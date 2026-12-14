import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 80
PANEL_THICKNESS = 5
SLOT_LENGTH = 30
SLOT_WIDTH = 6
SLOT_SPACING = 12
SLOT_COUNT = 5
SLOT_MARGIN = 10
SLOT_CENTER_X = 0
POCKET_WIDTH = 40
POCKET_HEIGHT = 30
POCKET_DEPTH = 3
POCKET_CENTER_X = 0
POCKET_CENTER_Y = 0
CHAMFER_SIZE = 1

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
slot_length_overall = SLOT_LENGTH + SLOT_WIDTH
slot_tools = s3d.at(s3d.extrude("Through slots", s3d.slot(slot_length_overall, SLOT_WIDTH), PANEL_THICKNESS), on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(x=SLOT_CENTER_X, y=-PANEL_HEIGHT / 2 + SLOT_MARGIN))
s3d.cut(panel, slot_tools)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=panel.face("bottom").move(x=POCKET_CENTER_X, y=POCKET_CENTER_Y))