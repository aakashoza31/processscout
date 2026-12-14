import sand3d as s3d

WIDTH = 80.0
HEIGHT = 40.0
THICKNESS = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 6.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 3.0
VENT_SLOTS_PER_SIDE = 3
VENT_SLOT_MARGIN = 5.0
MOUNT_HOLE_D = 4.0
MOUNT_HOLE_PITCH = 60.0
CHAMFER = 1.0

base = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER), THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH)

corner_tool = s3d.box("corner cutout", WIDTH * 0.2, HEIGHT * 0.2, THICKNESS)
s3d.cut(base, s3d.at(corner_tool, on=s3d.grid(2, 2, WIDTH, HEIGHT)))

x_edge_pitch = (HEIGHT - 2 * VENT_SLOT_MARGIN) / (VENT_SLOTS_PER_SIDE - 1)
y_edge_pitch = (WIDTH - 2 * VENT_SLOT_MARGIN) / (VENT_SLOTS_PER_SIDE - 1)
x_right = s3d.grid(1, VENT_SLOTS_PER_SIDE, 0, x_edge_pitch).move(x=WIDTH / 2 - VENT_SLOT_WIDTH / 2)
x_left = s3d.grid(1, VENT_SLOTS_PER_SIDE, 0, x_edge_pitch).move(x=-WIDTH / 2 + VENT_SLOT_WIDTH / 2)
y_top = s3d.grid(VENT_SLOTS_PER_SIDE, 1, y_edge_pitch).move(y=HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)
y_bottom = s3d.grid(VENT_SLOTS_PER_SIDE, 1, y_edge_pitch).move(y=-HEIGHT / 2 + VENT_SLOT_HEIGHT / 2)
right_slots = s3d.at(s3d.box("right vents", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, THICKNESS), on=x_right)
left_slots = s3d.at(s3d.box("left vents", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, THICKNESS), on=x_left)
top_slots = s3d.at(s3d.box("top vents", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, THICKNESS), on=y_top)
bottom_slots = s3d.at(s3d.box("bottom vents", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, THICKNESS), on=y_bottom)
s3d.cut(base, right_slots, left_slots, top_slots, bottom_slots)
s3d.hole(base, MOUNT_HOLE_D, on=s3d.grid(2, 1, MOUNT_HOLE_PITCH))