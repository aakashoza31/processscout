import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
MOUNT_TAB_WIDTH = 12.0
MOUNT_TAB_THICKNESS = 5.0
MOUNT_TAB_OFFSET = 5.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 30.0
SLOT_SPACING = 10.0
POCKET_RADIUS = 15.0
POCKET_DEPTH = 12.0
POCKET_CHAMFER = 1.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8

base = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
tab_y_length = PLATE_HEIGHT - 2 * MOUNT_TAB_OFFSET
tab_x = PLATE_WIDTH / 2 + MOUNT_TAB_WIDTH / 2
left_tab = s3d.at(s3d.box("left_tab", MOUNT_TAB_WIDTH, tab_y_length, MOUNT_TAB_THICKNESS), x=-tab_x)
right_tab = s3d.at(s3d.box("right_tab", MOUNT_TAB_WIDTH, tab_y_length, MOUNT_TAB_THICKNESS), x=tab_x)
s3d.join(base, left_tab, right_tab)
usable_width = PLATE_WIDTH - 2 * MOUNT_TAB_WIDTH
max_slots = int((usable_width + SLOT_SPACING) // (SLOT_WIDTH + SLOT_SPACING))
slot_pitch = SLOT_WIDTH + SLOT_SPACING
start_x = -usable_width / 2 + SLOT_WIDTH / 2
slot_offset = start_x + slot_pitch * (max_slots - 1) / 2
slot_frames = s3d.grid(max_slots, 1, slot_pitch).move(x=slot_offset)
slot_tool = s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, PLATE_THICKNESS + 0.01)
s3d.cut(base, s3d.at(slot_tool, on=slot_frames))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, depth=CLEARANCE_HOLE_DEPTH + CHAMFER_DISTANCE)
