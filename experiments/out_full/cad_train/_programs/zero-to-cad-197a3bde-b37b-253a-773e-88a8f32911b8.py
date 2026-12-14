import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 80
THICKNESS = 5
BORDER_BEVEL = 3
RIB_WIDTH = 20
RIB_EXTRA = 4
FILLET_RADIUS = 0.5
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_SPACING_X = 12
SLOT_SPACING_Y = 15
SLOTS_PER_SIDE = 4

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), THICKNESS)
merged_slot_length = SLOT_LENGTH + (SLOTS_PER_SIDE - 1) * SLOT_SPACING_X
first_center_x = -PANEL_WIDTH / 2 + BORDER_BEVEL + SLOT_LENGTH / 2
merged_center_x = first_center_x + (SLOTS_PER_SIDE - 1) * SLOT_SPACING_X / 2
slot_frames = [panel.face("top").move(x=merged_center_x, y=RIB_WIDTH / 2 + SLOT_SPACING_Y / 2), panel.face("top").move(x=merged_center_x, y=-RIB_WIDTH / 2 - SLOT_SPACING_Y / 2)]
s3d.pocket(panel, s3d.rect(merged_slot_length, SLOT_WIDTH), depth=THICKNESS, on=slot_frames)