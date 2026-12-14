import sand3d as s3d

BLOCK_LENGTH = 3000
BLOCK_WIDTH = 2000
BLOCK_DEPTH = 1500
PANEL_WIDTH = 490
PANEL_HEIGHT = 490
PANEL_GAP = 5
PANEL_COLUMNS = 3
PANEL_ROWS = 2
PANEL_DEPTH = 2.5

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_DEPTH)
layout_width = PANEL_COLUMNS * PANEL_WIDTH + (PANEL_COLUMNS - 1) * PANEL_GAP
layout_height = PANEL_ROWS * PANEL_HEIGHT + PANEL_GAP
panel_start_x = -layout_width / 2
panel_start_y = -layout_height / 2
panel = s3d.box("Panel seam", PANEL_WIDTH, PANEL_HEIGHT, PANEL_DEPTH)
panels = s3d.at(panel, on=s3d.grid(PANEL_COLUMNS, PANEL_ROWS, PANEL_WIDTH + PANEL_GAP, PANEL_HEIGHT + PANEL_GAP).move(x=panel_start_x + PANEL_WIDTH / 2, y=panel_start_y + PANEL_HEIGHT / 2), z=BLOCK_DEPTH - PANEL_DEPTH)
s3d.cut(block, panels)
s3d.at(block, z=0)