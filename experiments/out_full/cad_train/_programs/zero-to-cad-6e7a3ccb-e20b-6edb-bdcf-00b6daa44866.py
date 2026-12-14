import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 10.0
WALL_THICKNESS = 1.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 2.0
VENT_SPACING_X = 10.0
VENT_SPACING_Y = 8.0
VENT_ROWS = 4
VENT_COLS = 6
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING_X = 20.0
MOUNT_HOLE_SPACING_Y = 15.0
MOUNT_HOLE_ROWS = 2
MOUNT_HOLE_COLS = 2

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=FILLET_RADIUS), PANEL_THICKNESS)
s3d.pocket(panel, s3d.rect(PANEL_WIDTH - 2 * WALL_THICKNESS, PANEL_HEIGHT - 2 * WALL_THICKNESS), depth=WALL_THICKNESS, on=panel.face("bottom"))
vent_pattern_width = (VENT_COLS - 1) * VENT_SPACING_X + VENT_SLOT_WIDTH
vent_pattern_height = (VENT_ROWS - 1) * VENT_SPACING_Y + VENT_SLOT_HEIGHT
vent_x = (vent_pattern_width - VENT_SLOT_WIDTH) / 2
vent_y = (vent_pattern_height - VENT_SLOT_HEIGHT) / 2
vents = s3d.extrude("vent_slot", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), PANEL_THICKNESS)
s3d.cut(panel, s3d.at(vents, x=-vent_x, y=-vent_y), s3d.at(s3d.copy(vents), x=-vent_x, y=vent_y), s3d.at(s3d.copy(vents), x=vent_x, y=-vent_y), s3d.at(s3d.copy(vents), x=vent_x, y=vent_y))
mount_pattern_width = (MOUNT_HOLE_COLS - 1) * MOUNT_HOLE_SPACING_X + MOUNT_HOLE_DIAMETER
mount_pattern_height = (MOUNT_HOLE_ROWS - 1) * MOUNT_HOLE_SPACING_Y + MOUNT_HOLE_DIAMETER
mount_x = (mount_pattern_width - MOUNT_HOLE_DIAMETER) / 2
mount_y = (mount_pattern_height - MOUNT_HOLE_DIAMETER) / 2
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=s3d.grid(MOUNT_HOLE_COLS, MOUNT_HOLE_ROWS, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))