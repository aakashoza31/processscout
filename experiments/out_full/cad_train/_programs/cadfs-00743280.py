import sand3d as s3d

PANEL_WIDTH = 584.2
PANEL_HEIGHT = 215.9
PANEL_THICKNESS = 6.35
MODULE_PITCH = 76.2
MODULE_COUNT = 7
MODULE_WIDTH = 76.2
SLOT_WIDTH = 24.13
SLOT_HEIGHT = 6.35
SLOT_PITCH = 24.13
SLOT_COUNT = 6
PATTERN_BOTTOM = -80.05
COLUMN_GAP = 6.35
COLUMN_COUNT = 2

panel = s3d.extrude("Perforated panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
pattern_width = MODULE_COUNT * MODULE_PITCH
pattern_center_x = -234.66
pattern_center_y = PATTERN_BOTTOM + ((SLOT_COUNT - 1) * SLOT_PITCH + SLOT_HEIGHT) / 2
slot_pitch_x = SLOT_WIDTH + COLUMN_GAP
slot_x_start = pattern_center_x - pattern_width / 2 + (MODULE_WIDTH - (COLUMN_COUNT * SLOT_WIDTH + (COLUMN_COUNT - 1) * COLUMN_GAP)) / 2 + SLOT_WIDTH / 2
slot_y_start = pattern_center_y - ((SLOT_COUNT - 1) * SLOT_PITCH) / 2
cutters = s3d.at(s3d.extrude("slot cutters", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PANEL_THICKNESS + 2), on=s3d.grid(MODULE_COUNT * COLUMN_COUNT, SLOT_COUNT, slot_pitch_x, SLOT_PITCH).move(x=slot_x_start, y=slot_y_start), z=-1)
s3d.cut(panel, cutters)